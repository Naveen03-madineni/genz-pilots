import json
import math
import random
import re

from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from io import BytesIO

from django.db.models import Case, Count, IntegerField, Value, When
from django.http import FileResponse, Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.timezone import localtime
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from exams.lesson import explanation_payload
from exams.met_question_data import MET_CHAPTERS
from exams.atpl_question_data import ATPL_CHAPTERS
from exams.question_data import AR_CHAPTERS, NAV_CHAPTERS, NAV_PARTS, RAI_CHAPTERS, TG_CHAPTERS, TG_PARTS

CHAPTERS_BY_SUBJECT = {
    "air-regulations": AR_CHAPTERS,
    "meteorology": MET_CHAPTERS,
    "air-navigation": NAV_CHAPTERS,
    "tech-general": TG_CHAPTERS,
    "radio-aids": RAI_CHAPTERS,
}
CHAPTERS_BY_SUBJECT.update(ATPL_CHAPTERS)


def chapter_meta(subject_slug, chapter_id):
    for item in CHAPTERS_BY_SUBJECT.get(subject_slug, []):
        if item["id"] == chapter_id:
            return item
    return None

from .models import Attempt, AuditResult, AuditRun, Profile, Question, Subject

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
MOBILE_RE = re.compile(r"^[6-9]\d{9}$")


def parse_json(request):
    try:
        return json.loads(request.body.decode() or "{}")
    except json.JSONDecodeError:
        return None


def error(message, status=400):
    return JsonResponse({"error": message}, status=status)


def founder_email(user):
    return (user.email or user.username or "").strip().lower()


def is_founder(user):
    if not getattr(user, "is_authenticated", False):
        return False
    if founder_email(user) in getattr(settings, "FOUNDER_EMAILS", set()):
        return True
    profile = getattr(user, "profile", None)
    return bool(user.is_superuser or (profile and profile.role == Profile.ROLE_FOUNDER))


def promote_founder(user):
    if founder_email(user) not in getattr(settings, "FOUNDER_EMAILS", set()):
        return user
    changed = []
    if not user.is_staff:
        user.is_staff = True
        changed.append("is_staff")
    if not user.is_superuser:
        user.is_superuser = True
        changed.append("is_superuser")
    if changed:
        user.save(update_fields=changed)
    profile = getattr(user, "profile", None)
    if profile and profile.role != Profile.ROLE_FOUNDER:
        profile.role = Profile.ROLE_FOUNDER
        profile.save(update_fields=["role"])
    return user


def profile_payload(user):
    promote_founder(user)
    profile = user.profile
    attempts = list(user.attempts.all())
    percents = [a.percent for a in attempts]
    founder = is_founder(user)
    return {
        "name": profile.name,
        "mobile": profile.mobile,
        "email": user.email,
        "joined": localtime(user.date_joined).strftime("%d/%m/%Y"),
        "role": Profile.ROLE_FOUNDER if founder else profile.role or Profile.ROLE_STUDENT,
        "track": profile.track or "",
        "isFounder": founder,
        "stats": {
            "tests": len(attempts),
            "best": max(percents) if percents else None,
            "avg": round(sum(percents) / len(percents)) if percents else None,
        },
    }


def attempt_summary(attempt):
    return {
        "id": attempt.id,
        "title": attempt.title,
        "subjectId": attempt.subject_id_slug,
        "score": attempt.score,
        "total": attempt.total,
        "percent": attempt.percent,
        "when": localtime(attempt.created_at).strftime("%d/%m/%Y, %I:%M %p"),
    }


def attempt_detail(attempt):
    data = attempt_summary(attempt)
    data["review"] = attempt.review
    return data


def login_required_json(view):
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return error("Please log in.", 401)
        return view(request, *args, **kwargs)

    return wrapped


def founder_required(view):
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return error("Please log in.", 401)
        promote_founder(request.user)
        if not is_founder(request.user):
            return error("This page is for the founder only.", 403)
        return view(request, *args, **kwargs)

    return wrapped


@require_GET
def me(request):
    if not request.user.is_authenticated:
        return error("Please log in.", 401)
    return JsonResponse(profile_payload(request.user))


@require_POST
def signup(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    name = str(data.get("name") or "").strip()
    mobile = str(data.get("mobile") or "").strip()
    email = str(data.get("email") or "").strip().lower()
    password = str(data.get("password") or "")

    if len(name) < 3:
        return error("Enter your full name.")
    if not MOBILE_RE.match(mobile):
        return error("Enter a valid 10-digit Indian mobile number.")
    if not EMAIL_RE.match(email):
        return error("Enter a valid email ID.")
    if len(password) < 6:
        return error("Password must be at least 6 characters.")
    if User.objects.filter(username=email).exists():
        return error("This email already has an account. Log in instead.")

    user = User.objects.create_user(username=email, email=email, password=password)
    Profile.objects.create(user=user, name=name, mobile=mobile)
    login(request, user)
    return JsonResponse(profile_payload(user))


@require_POST
def login_view(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    email = str(data.get("email") or "").strip().lower()
    password = str(data.get("password") or "")
    user = authenticate(request, username=email, password=password)
    if user is None:
        return error("Email or password does not match.")
    login(request, user)
    return JsonResponse(profile_payload(user))


@require_POST
def logout_view(request):
    logout(request)
    return JsonResponse({"ok": True})


@require_POST
def password_reset(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    email = str(data.get("email") or "").strip().lower()
    mobile = str(data.get("mobile") or "").strip()
    password = str(data.get("password") or "")

    if not EMAIL_RE.match(email):
        return error("Enter a valid email ID.")
    if not MOBILE_RE.match(mobile):
        return error("Enter the 10-digit mobile number on this account.")
    if len(password) < 6:
        return error("Password must be at least 6 characters.")

    user = User.objects.filter(username=email).first()
    profile = Profile.objects.filter(user=user).first() if user else None
    if user is None or profile is None or profile.mobile != mobile:
        return error("Email and mobile number do not match.")

    user.set_password(password)
    user.save(update_fields=["password"])
    login(request, user)
    return JsonResponse(profile_payload(user))


@require_GET
@founder_required
def studio(request):
    students = []
    for account in User.objects.select_related("profile").order_by("-date_joined"):
        if is_founder(account):
            continue
        profile = getattr(account, "profile", None)
        tests = account.attempts.count()
        students.append(
            {
                "name": profile.name if profile else account.username,
                "email": account.email,
                "mobile": profile.mobile if profile else "",
                "joined": localtime(account.date_joined).strftime("%d/%m/%Y"),
                "tests": tests,
            }
        )
    subjects_rows = [
        {"name": s.name, "count": s.questions.count()}
        for s in Subject.objects.all()
    ]
    flagged = Question.objects.filter(needs_review=True).count()
    return JsonResponse(
        {
            "students": students,
            "studentCount": len(students),
            "subjects": subjects_rows,
            "questionCount": Question.objects.count(),
            "flaggedCount": flagged,
            "attemptCount": Attempt.objects.count(),
        }
    )


def _audit_counts():
    from django.db.models import Count

    rows = AuditResult.objects.values("status").annotate(n=Count("id"))
    by_status = {r["status"]: r["n"] for r in rows}
    total_q = Question.objects.count()
    audited = AuditResult.objects.exclude(question_id=None).values("question_id").distinct().count()
    remaining_by = {}
    for s in Subject.objects.all():
        remaining_by[s.slug] = {
            "id": s.slug,
            "name": s.name,
            "total": s.questions.count(),
            "verified": s.questions.filter(audit_results__status=AuditResult.STATUS_VERIFIED).distinct().count(),
        }
    audited_ids = set(
        AuditResult.objects.exclude(question_id=None).values_list("question_id", flat=True)
    )
    for s in Subject.objects.all():
        remaining_by[s.slug]["remaining"] = s.questions.exclude(id__in=audited_ids).count()
    return {
        "questionCount": total_q,
        "auditedCount": audited,
        "remaining": max(0, total_q - audited),
        "byStatus": by_status,
        "subjects": list(remaining_by.values()),
        "lastRun": None,
    }


def serialize_audit_result(row, detail=False):
    payload = {
        "id": row.id,
        "status": row.status,
        "subject": row.subject_slug,
        "chapter": row.chapter_slug,
        "text": row.frozen_text,
        "confidence": row.confidence,
        "evidenceOk": row.evidence_ok,
        "duplicateOf": row.duplicate_of_id,
        "founderNote": row.founder_note,
        "createdAt": localtime(row.created_at).strftime("%d/%m/%Y %H:%M"),
    }
    if detail:
        payload.update(
            {
                "options": row.frozen_options,
                "storedAnswer": row.frozen_answer,
                "storedExplain": row.frozen_explain,
                "independentAnswer": row.independent_answer,
                "reasoning": row.reasoning,
                "references": row.references,
                "issues": row.issues,
                "founderNote": row.founder_note,
            }
        )
    return payload


@require_GET
@founder_required
def studio_audit_summary(request):
    data = _audit_counts()
    last = AuditRun.objects.first()
    if last:
        data["lastRun"] = {
            "id": last.id,
            "status": last.status,
            "processed": last.processed,
            "counts": last.counts,
            "provider": last.provider,
            "model": last.model_name,
            "note": last.note,
            "startedAt": localtime(last.started_at).strftime("%d/%m/%Y %H:%M"),
        }
    from exams.audit_engine import llm_configured

    data["llmReady"] = llm_configured()
    return JsonResponse(data)


@require_GET
@founder_required
def studio_audit_results(request):
    status = (request.GET.get("status") or "").strip()
    subject = (request.GET.get("subject") or "").strip()
    rows = AuditResult.objects.all()
    if status:
        rows = rows.filter(status=status)
    else:
        rows = rows.exclude(status=AuditResult.STATUS_VERIFIED)
    if subject:
        rows = rows.filter(subject_slug=subject)
    rows = rows[:80]
    return JsonResponse({"results": [serialize_audit_result(r) for r in rows]})


@require_GET
@founder_required
def studio_audit_detail(request, pk):
    row = get_object_or_404(AuditResult, pk=pk)
    return JsonResponse(serialize_audit_result(row, detail=True))


@require_POST
@founder_required
def studio_audit_start(request):
    from exams.audit_engine import llm_configured, run_audit_batch

    data = parse_json(request) or {}
    batch = min(max(int(data.get("batchSize") or 3), 1), 10)
    subject = str(data.get("subject") or "").strip()
    duplicates_only = bool(data.get("duplicatesOnly"))
    if not duplicates_only and not llm_configured():
        return error("Set OPENAI_API_KEY or ANTHROPIC_API_KEY on the server, or run duplicates-only.", 400)
    try:
        run = run_audit_batch(
            batch_size=batch,
            started_by=request.user,
            subject_slug=subject,
            duplicates_only=duplicates_only,
        )
    except Exception as exc:
        return error(str(exc)[:400], 500)
    return JsonResponse(
        {
            "runId": run.id,
            "status": run.status,
            "processed": run.processed,
            "counts": run.counts,
            "note": run.note,
        }
    )


@require_POST
@founder_required
def studio_audit_note(request, pk):
    row = get_object_or_404(AuditResult, pk=pk)
    data = parse_json(request) or {}
    row.founder_note = str(data.get("note") or "")[:4000]
    row.save(update_fields=["founder_note"])
    return JsonResponse({"ok": True})


@require_POST
@founder_required
def studio_audit_set_status(request, pk):
    """Founder review of an audit row. Never edits Question text/options/answer."""
    row = get_object_or_404(AuditResult, pk=pk)
    data = parse_json(request) or {}
    wanted = str(data.get("status") or "").strip()
    allowed = {
        AuditResult.STATUS_VERIFIED,
        AuditResult.STATUS_EXPERT,
        AuditResult.STATUS_INCORRECT,
        AuditResult.STATUS_OUTDATED,
    }
    if wanted not in allowed:
        return error("Choose verified, needs_expert_review, incorrect, or outdated.")
    note = str(data.get("note") or row.founder_note or "")[:4000]
    row.status = wanted
    row.founder_note = note
    row.save(update_fields=["status", "founder_note"])
    return JsonResponse(serialize_audit_result(row, detail=True))


def subject_queryset_for(user):
    track = (getattr(user.profile, "track", "") or "").strip().lower()
    qs = Subject.objects.all()
    if track == "atpl":
        return qs.filter(slug__startswith="atpl-")
    if track == "cpl":
        return qs.exclude(slug__startswith="atpl-")
    return qs.none()


@require_POST
@login_required_json
def set_track(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    track = str(data.get("track") or "").strip().lower()
    if track not in ("cpl", "atpl"):
        return error("Choose CPL or ATPL.")
    profile = request.user.profile
    profile.track = track
    profile.save(update_fields=["track"])
    return JsonResponse(profile_payload(request.user))


@require_GET
@login_required_json
def subjects(request):
    verified_by_subject = dict(
        Question.objects.filter(audit_results__status=AuditResult.STATUS_VERIFIED)
        .values("subject_id")
        .annotate(n=Count("id", distinct=True))
        .values_list("subject_id", "n")
    )
    rows = []
    for s in subject_queryset_for(request.user):
        qcount = s.questions.count()
        rows.append(
            {
                "id": s.slug,
                "name": s.name,
                "code": s.code,
                "duration": s.duration,
                "blurb": dgca_blurb(s.slug, s.blurb),
                "questionCount": qcount,
                "verifiedCount": verified_by_subject.get(s.id, 0),
            }
        )
    return JsonResponse({"subjects": rows})


def serialize_questions(qs):
    return [{"id": q.id, "q": q.text, "options": q.options} for q in qs]


@require_GET
@login_required_json
def reveal_question(request, pk):
    question = get_object_or_404(Question, pk=pk)
    lesson = explanation_payload(question, request.GET.get("chosen"))
    lesson["studyRef"] = study_reference(question)
    return JsonResponse({"answer": question.answer, **lesson})


def study_reference(question):
    if question.subject.slug != "meteorology":
        return ""
    topic = question.study_ref or question.syllabus_objective or "Aviation Meteorology"
    return (
        f"Recommended reading: I.C. Joshi, Aviation Meteorology — {topic}. "
        "This question is original Genz Pilots practice, not copied from that book."
    )


SPEECH_LANGS = {
    "hi": {"memory": "hi-IN", "gtts": "hi"},
    "te": {"memory": "te-IN", "gtts": "te"},
    "ta": {"memory": "ta-IN", "gtts": "ta"},
    "kn": {"memory": "kn-IN", "gtts": "kn"},
    "ml": {"memory": "ml-IN", "gtts": "ml"},
}
_speech_cache = {}


def _split_speech(text, limit=400):
    parts = []
    current = ""
    for sentence in re.split(r"(?<=[.!?])\s+", text):
        piece = sentence.strip()
        if not piece:
            continue
        if len(current) + len(piece) + 1 <= limit:
            current = f"{current} {piece}".strip()
        else:
            if current:
                parts.append(current)
            if len(piece) <= limit:
                current = piece
            else:
                for i in range(0, len(piece), limit):
                    parts.append(piece[i : i + limit])
                current = ""
    if current:
        parts.append(current)
    return parts or [text[:limit]]


def _translate_to(lang, text):
    from deep_translator import MyMemoryTranslator

    target = SPEECH_LANGS[lang]["memory"]
    translated = []
    for chunk in _split_speech(text):
        translated.append(MyMemoryTranslator(source="en-GB", target=target).translate(chunk))
    return " ".join(translated)


def _tts_mp3(text, gtts_lang):
    from gtts import gTTS

    piece = (text or "").strip()
    if not piece:
        return b""
    buf = BytesIO()
    gTTS(text=piece[:4000], lang=gtts_lang, slow=False).write_to_fp(buf)
    return buf.getvalue()


def _native(lang, english):
    return _tts_mp3(_translate_to(lang, english), SPEECH_LANGS[lang]["gtts"])


@require_POST
@login_required_json
def speak_audio(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    text = str(data.get("text") or "").strip()
    lang = str(data.get("lang") or "")
    if lang not in SPEECH_LANGS:
        return error("Choose Hindi, Telugu, Tamil, Kannada or Malayalam.")
    if not text:
        return error("Nothing to read.")
    text = text[:4000]
    cached = _speech_cache.get((lang, text))
    if cached:
        return HttpResponse(cached, content_type="audio/mpeg")
    try:
        translated = _translate_to(lang, text)
        from gtts import gTTS

        buf = BytesIO()
        gTTS(text=translated, lang=SPEECH_LANGS[lang]["gtts"], slow=False).write_to_fp(buf)
        audio = buf.getvalue()
    except Exception:
        return error("Could not speak that language. Check internet and try again.")
    if len(_speech_cache) > 80:
        _speech_cache.clear()
    _speech_cache[(lang, text)] = audio
    return HttpResponse(audio, content_type="audio/mpeg")


@require_POST
@login_required_json
def tutor_speak(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    lang = str(data.get("lang") or "")
    mode = str(data.get("mode") or "")
    if lang not in SPEECH_LANGS:
        return error("Choose Hindi, Telugu, Tamil, Kannada or Malayalam.")
    if mode not in ("question", "result"):
        return error("Unknown voice lesson.")
    cache_key = json.dumps(data, sort_keys=True)[:8000]
    cached = _speech_cache.get(cache_key)
    if cached:
        return HttpResponse(cached, content_type="audio/mpeg")
    letters = "ABCD"
    clips = []
    try:
        if mode == "question":
            number = int(data.get("number") or 1)
            question = str(data.get("question") or "").strip()
            options = data.get("options") or []
            if not isinstance(options, list):
                options = []
            clips.append(_tts_mp3(f"Question {number}. {question}", "en"))
            clips.append(
                _native(
                    lang,
                    f"In simple words, this question is asking: {question}",
                )
            )
            for index, option in enumerate(options[:4]):
                option_text = str(option or "").strip()
                letter = letters[index]
                clips.append(_tts_mp3(f"Option {letter}. {option_text}", "en"))
                clips.append(_native(lang, f"This option means: {option_text}"))
        else:
            explain = str(data.get("explain") or "").strip()
            correct_letter = str(data.get("correctLetter") or "").strip()
            correct_text = str(data.get("correctText") or "").strip()
            if data.get("correct"):
                clips.append(_native(lang, "Your answer is correct."))
                why = "This is why the answer is correct."
                if explain:
                    why = f"{why} {explain}"
                clips.append(_native(lang, why))
            else:
                clips.append(_native(lang, "Your answer is wrong."))
                why = "This is why the answer is wrong."
                if explain:
                    why = f"{why} {explain}"
                clips.append(_native(lang, why))
                if correct_letter:
                    clips.append(_native(lang, f"The correct option is {correct_letter}."))
                if correct_text:
                    clips.append(_tts_mp3(correct_text, "en"))
                    clips.append(_native(lang, f"That correct option means: {correct_text}"))
        audio = b"".join(clip for clip in clips if clip)
        if not audio:
            return error("Could not build the voice lesson.")
    except Exception:
        return error("Could not speak that language. Check internet and try again.")
    if len(_speech_cache) > 80:
        _speech_cache.clear()
    _speech_cache[cache_key] = audio
    return HttpResponse(audio, content_type="audio/mpeg")


# Published CPL computer-paper sitting used by DGCA training schools.
# Pass mark is in CAR Section 7 Series B Part I (70%). These papers are practice, not official DGCA questions.
DGCA_FULL = {
    "air-navigation": {"questions": 100, "minutes": 180, "marks": 1},
    "meteorology": {"questions": 50, "minutes": 120, "marks": 2},
    "air-regulations": {"questions": 50, "minutes": 120, "marks": 2},
}


def dgca_blurb(slug, fallback):
    spec = DGCA_FULL.get(slug)
    if not spec:
        return fallback
    mark = "1 mark each" if spec["marks"] == 1 else f"{spec['marks']} marks each"
    hours, mins = divmod(spec["minutes"], 60)
    clock = f"{hours} hours" if not mins else f"{hours} h {mins} min"
    return (
        f"DGCA paper: {spec['questions']} questions, {clock}, {mark}. "
        "Pass 70%. No negative marking."
    )


def exam_meta(slug, available, *, full=False, subject_duration=60):
    """Timer and marks for one sitting. Chapter time uses the same minutes-per-question as the full paper."""
    spec = DGCA_FULL.get(slug)
    available = max(0, available)
    if spec and full:
        count = min(spec["questions"], available)
        if available >= spec["questions"]:
            minutes = spec["minutes"]
        else:
            minutes = max(1, math.ceil(count * spec["minutes"] / spec["questions"])) if count else spec["minutes"]
        marks = spec["marks"]
        kind = "dgca"
    elif spec:
        count = available
        minutes = max(1, math.ceil(count * spec["minutes"] / spec["questions"])) if count else 1
        marks = spec["marks"]
        kind = "chapter"
    else:
        count = available
        paced = max(1, math.ceil(count * 1.5)) if count else 1
        minutes = max(subject_duration, paced) if full else paced
        marks = 1
        kind = "practice"
    total_marks = count * marks
    pass_marks = math.ceil(total_marks * 70 / 100) if total_marks else 0
    if kind == "dgca":
        pace = "This uses the CPL computer-paper length."
    elif kind == "chapter":
        pace = "Chapter practice uses the same time per question as that DGCA paper."
    else:
        pace = "Practice sitting. Pass mark is still 70%, with no negative marking."
    mark_word = "mark" if marks == 1 else "marks"
    instructions = (
        f"{count} questions · {minutes} minutes · {marks} {mark_word} each · {total_marks} marks. "
        f"Pass mark {pass_marks} (70%). No negative marking. "
        "Four options, one correct. Tap an option to select it. Clear response removes it. "
        "Save & next keeps it and moves on. Mark for review flags the question. "
        f"The paper submits itself when the clock reaches zero. {pace} "
        "This is Genz Pilots practice, not an official DGCA paper."
    )
    return {
        "questionCount": count,
        "duration": minutes,
        "marksEach": marks,
        "passPercent": 70,
        "negativeMarking": False,
        "paperKind": kind,
        "instructions": instructions,
    }


@require_GET
@login_required_json
def chapters(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    catalog = list(CHAPTERS_BY_SUBJECT.get(slug, []))
    if catalog:
        count_map = dict(
            subject.questions.values("chapter_slug").annotate(n=Count("id")).values_list("chapter_slug", "n")
        )
        verified_map = dict(
            subject.questions.filter(audit_results__status=AuditResult.STATUS_VERIFIED)
            .values("chapter_slug")
            .annotate(n=Count("id", distinct=True))
            .values_list("chapter_slug", "n")
        )
        total = subject.questions.count()
        total_verified = subject.questions.filter(audit_results__status=AuditResult.STATUS_VERIFIED).distinct().count()
        rows = []
        for item in catalog:
            if item["id"] == "_all":
                count = total
                verified = total_verified
            elif item["id"] == "tg-calculations":
                count = sum(
                    n for slug, n in count_map.items() if str(slug).startswith("tg-calc-")
                )
                verified = sum(
                    n for slug, n in verified_map.items() if str(slug).startswith("tg-calc-")
                )
            else:
                count = count_map.get(item["id"], 0)
                verified = verified_map.get(item["id"], 0)
            extra = {}
            if slug == "air-regulations" and item["id"] == "rules-air" and count >= 150:
                checked = subject.questions.filter(
                    chapter_slug="rules-air",
                    source_note__contains="chapter-match",
                ).count()
                extra = {
                    "sets": math.ceil(count / 30),
                    "setSize": 30,
                    "setDuration": 30,
                    "checkedSetSize": checked,
                }
            sitting = exam_meta(slug, count, full=False)
            rows.append(
                {
                    **item,
                    "count": count,
                    "verifiedCount": verified,
                    "duration": sitting["duration"],
                    "marksEach": sitting["marksEach"],
                    **extra,
                }
            )
        hint = (
            "Practice every chapter here. Each card shows question count and how many "
            "the audit has marked verified. Unverified questions stay available for practice."
        )
        if slug == "meteorology":
            hint = (
                "Practice Met chapter by chapter. Counts are original Genz Pilots Q&A "
                "(not I.C. Joshi, not official DGCA papers). Verified = audit passed."
            )
        elif slug == "air-regulations":
            hint = (
                "Practice AR chapter by chapter, including human factors as chapters 23 to 26. "
                "Counts follow R.K. Bali 16th ed. headings only — questions are original, not copied. "
                "Verified = audit passed. Combined is a 50-question mix."
            )
        elif slug == "air-navigation":
            hint = (
                "Air Navigation has three DGCA parts: General Navigation, Aircraft Instruments and Radio Navigation. "
                "General Navigation uses chapters 1 to 16. Aircraft Instruments includes the separate Calculations set."
            )
        elif slug == "radio-aids":
            hint = (
                "Radio Navigation chapters: propagation, VDF, ADF, VOR, DME, ILS, radar and GNSS."
            )
        elif slug == "tech-general":
            hint = (
                "Technical General has two parts: chapter-wise theory, and Calculations. "
                "Counts are from the live bank. Verified = audit passed."
            )
        full = exam_meta(slug, total, full=True, subject_duration=subject.duration)
        payload = {
            "subject": subject.name,
            "subjectId": subject.slug,
            "chapters": rows,
            "combinedCount": total,
            "combinedVerified": total_verified,
            "combinedDuration": full["duration"],
            "paperQuestions": full["questionCount"],
            "marksEach": full["marksEach"],
            "passPercent": full["passPercent"],
            "hint": hint,
        }
        if slug == "air-navigation":
            radio_subject = Subject.objects.filter(slug="radio-aids").first()
            radio_count = radio_subject.questions.count() if radio_subject else 0
            parts = []
            for part in NAV_PARTS:
                count = sum(row["count"] for row in rows if row.get("part") == part["id"])
                if part["id"] == "radio":
                    count += radio_count
                parts.append({**part, "count": count})
            payload["parts"] = parts
            payload["radioSubjectId"] = "radio-aids"
        elif slug == "tech-general":
            calc_count = next(
                (row["count"] for row in rows if row["id"] == "tg-calculations"),
                0,
            )
            payload["parts"] = [
                {**TG_PARTS[0], "count": total - calc_count},
                {**TG_PARTS[1], "count": calc_count},
            ]
        return JsonResponse(payload)
    total = subject.questions.count()
    total_verified = subject.questions.filter(audit_results__status=AuditResult.STATUS_VERIFIED).distinct().count()
    return JsonResponse(
        {
            "subject": subject.name,
            "subjectId": subject.slug,
            "chapters": [],
            "combinedCount": total,
            "combinedVerified": total_verified,
            "combinedDuration": exam_meta(slug, total, full=True, subject_duration=subject.duration)["duration"],
            "paperQuestions": exam_meta(slug, total, full=True, subject_duration=subject.duration)["questionCount"],
            "hint": (
                "Practice this subject here. Question counts are from the live bank. "
                "Verified = audit passed."
            ),
        }
    )


@require_GET
@login_required_json
def paper(request, slug):
    if slug == "mixed":
        questions = list(subject_queryset_for(request.user).prefetch_related("questions"))
        pool = []
        for subject in questions:
            pool.extend(list(subject.questions.all()))
        random.shuffle(pool)
        questions = pool[:12]
        sitting = exam_meta("", len(questions), full=False)
        return JsonResponse(
            {
                "title": "Full DGCA mix",
                "subjectId": "mixed",
                "duration": sitting["duration"],
                "marksEach": sitting["marksEach"],
                "passPercent": sitting["passPercent"],
                "negativeMarking": False,
                "paperKind": "practice",
                "instructions": sitting["instructions"],
                "questions": serialize_questions(questions),
            }
        )
    subject = get_object_or_404(Subject, slug=slug)
    chapter = request.GET.get("chapter") or ""
    questions = subject.questions.all()
    title = subject.name
    if chapter == "tg-calculations":
        questions = questions.filter(chapter_slug__startswith="tg-calc-")
        title = "Calculations"
        questions = list(questions.order_by("id"))
        sitting = exam_meta(slug, len(questions), full=False)
    elif chapter and chapter != "_all":
        questions = questions.filter(chapter_slug=chapter)
        match = chapter_meta(subject.slug, chapter)
        title = match["name"] if match else chapter
        questions = list(
            questions.annotate(
                match_rank=Case(
                    When(source_note__contains="chapter-match", then=Value(0)),
                    default=Value(1),
                    output_field=IntegerField(),
                )
            ).order_by("match_rank", "id")
        )
        sitting = exam_meta(slug, len(questions), full=False)
    else:
        pool = list(questions)
        sitting = exam_meta(slug, len(pool), full=True, subject_duration=subject.duration)
        take = sitting["questionCount"]
        questions = random.sample(pool, take) if take and take < len(pool) else pool
        if slug in DGCA_FULL:
            title = f"{subject.name} · DGCA paper"
    return JsonResponse(
        {
            "title": title,
            "subjectId": f"{subject.slug}:{chapter}" if chapter else subject.slug,
            "duration": sitting["duration"],
            "marksEach": sitting["marksEach"],
            "passPercent": sitting["passPercent"],
            "negativeMarking": sitting["negativeMarking"],
            "paperKind": sitting["paperKind"],
            "instructions": sitting["instructions"],
            "questions": serialize_questions(questions),
        }
    )


@require_GET
@login_required_json
def chapter_set(request, chapter, num):
    if chapter != "rules-air":
        return error("Chapter sets are only ready for Rules of the Air.")
    base = Question.objects.filter(subject__slug="air-regulations", chapter_slug=chapter)
    matched = list(base.filter(source_note__contains="chapter-match").order_by("id"))
    unmatched = list(base.exclude(source_note__contains="chapter-match").order_by("id"))
    ordered = matched + unmatched
    size = 30
    set_count = math.ceil(len(ordered) / size) if ordered else 0
    if num < 1 or num > set_count:
        return error("Choose a set from the chapter list.")
    start = (num - 1) * size
    picked = ordered[start : start + size]
    match = next((c for c in AR_CHAPTERS if c["id"] == chapter), None)
    chapter_name = match["name"] if match else "Rules of the air"
    sitting = exam_meta("air-regulations", len(picked), full=False)
    return JsonResponse(
        {
            "title": f"{chapter_name} · Set {num}",
            "subjectId": f"air-regulations:{chapter}:set-{num}",
            "duration": sitting["duration"],
            "marksEach": sitting["marksEach"],
            "passPercent": sitting["passPercent"],
            "negativeMarking": sitting["negativeMarking"],
            "paperKind": sitting["paperKind"],
            "instructions": sitting["instructions"],
            "questions": serialize_questions(picked),
        }
    )


@require_GET
@login_required_json
def mock_paper(request, num):
    if num < 1 or num > 10:
        return error("Choose a set from 1 to 10.")
    pool = list(
        Question.objects.select_related("subject").filter(subject__in=subject_queryset_for(request.user))
    )
    rng = random.Random(1000 + num)
    rng.shuffle(pool)
    picked = pool[:50]
    if not picked:
        return error("No questions loaded yet. Run: python manage.py load_questions")
    sitting = exam_meta("", len(picked), full=False)
    return JsonResponse(
        {
            "title": f"Full syllabus set {num}",
            "subjectId": f"mock-{num}",
            "duration": sitting["duration"],
            "marksEach": sitting["marksEach"],
            "passPercent": sitting["passPercent"],
            "negativeMarking": sitting["negativeMarking"],
            "paperKind": "practice",
            "instructions": sitting["instructions"],
            "questions": serialize_questions(picked),
        }
    )


@require_http_methods(["GET", "POST"])
@login_required_json
def attempts(request):
    if request.method == "GET":
        return JsonResponse({"attempts": [attempt_summary(a) for a in request.user.attempts.all()]})

    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    subject_id = str(data.get("subjectId") or "")
    raw_answers = data.get("answers") or []
    if not isinstance(raw_answers, list) or not raw_answers:
        return error("Submit at least the paper questions.")

    question_ids = [item.get("questionId") for item in raw_answers]
    questions = {q.id: q for q in Question.objects.filter(id__in=question_ids).select_related("subject")}
    if len(questions) != len(question_ids):
        return error("One or more questions were not found.")

    review = []
    score = 0
    for item in raw_answers:
        question = questions[item.get("questionId")]
        chosen = item.get("chosen")
        if chosen is not None:
            try:
                chosen = int(chosen)
            except (TypeError, ValueError):
                chosen = None
        ok = chosen == question.answer
        if ok:
            score += 1
        lesson = explanation_payload(question, chosen)
        lesson["studyRef"] = study_reference(question)
        review.append(
            {
                "q": question.text,
                "options": question.options,
                "answer": question.answer,
                "chosen": chosen,
                "subject": question.subject.name,
                **lesson,
            }
        )

    total = len(review)
    percent = round((score / total) * 100) if total else 0
    if subject_id.startswith("mock-"):
        title = f"Full syllabus set {subject_id.split('-', 1)[-1]}"
    elif ":set-" in subject_id:
        parts = subject_id.split(":")
        chapter = parts[1] if len(parts) > 1 else ""
        set_no = parts[-1].replace("set-", "")
        match = chapter_meta("air-regulations", chapter) or chapter_meta("meteorology", chapter)
        base = match["name"] if match else "Chapter"
        title = f"{base} · Set {set_no}"
    elif ":" in subject_id:
        chapter = subject_id.split(":", 1)[1]
        slug_part = subject_id.split(":", 1)[0]
        match = chapter_meta(slug_part, chapter) or chapter_meta("air-regulations", chapter) or chapter_meta(
            "meteorology", chapter
        )
        title = match["name"] if match else "Chapter practice"
    elif subject_id == "mixed":
        title = "Full DGCA mix"
    else:
        subject = Subject.objects.filter(slug=subject_id).first()
        title = f"{subject.name} · Combined" if subject else "Practice test"

    attempt = Attempt.objects.create(
        user=request.user,
        subject_id_slug=subject_id,
        title=title,
        score=score,
        total=total,
        percent=percent,
        review=review,
    )
    return JsonResponse(attempt_detail(attempt))


@require_GET
@login_required_json
def attempt_detail_view(request, pk):
    attempt = get_object_or_404(Attempt, pk=pk, user=request.user)
    return JsonResponse(attempt_detail(attempt))


@ensure_csrf_cookie
def frontend(request, path=""):
    relative = path.strip("/") or "index.html"
    root = settings.FRONTEND_DIR.resolve()
    full = (settings.FRONTEND_DIR / relative).resolve()
    if root not in full.parents and full != root:
        raise Http404()
    if not full.is_file():
        if relative in {"about", "contact", "login", "signup"}:
            full = root / "index.html"
        else:
            raise Http404()
    content_type = None
    if full.suffix == ".js":
        content_type = "application/javascript"
    elif full.suffix == ".css":
        content_type = "text/css"
    elif full.suffix == ".html":
        content_type = "text/html"
    elif full.suffix == ".json":
        content_type = "application/json"
    elif full.suffix == ".svg":
        content_type = "image/svg+xml"
    return FileResponse(full.open("rb"), content_type=content_type)
