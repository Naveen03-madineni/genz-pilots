import json
import random
import re

from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from io import BytesIO

from django.http import FileResponse, Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.utils.timezone import localtime
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from exams.met_question_data import MET_CHAPTERS
from exams.question_data import AR_CHAPTERS, HF_CHAPTERS, NAV_CHAPTERS

CHAPTERS_BY_SUBJECT = {
    "air-regulations": AR_CHAPTERS,
    "meteorology": MET_CHAPTERS,
    "human-perf": HF_CHAPTERS,
    "air-navigation": NAV_CHAPTERS,
}


def chapter_meta(subject_slug, chapter_id):
    for item in CHAPTERS_BY_SUBJECT.get(subject_slug, []):
        if item["id"] == chapter_id:
            return item
    return None

from .models import Attempt, Profile, Question, Subject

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


@require_GET
@login_required_json
def subjects(request):
    rows = [
        {
            "id": s.slug,
            "name": s.name,
            "code": s.code,
            "duration": s.duration,
            "blurb": s.blurb,
        }
        for s in Subject.objects.all()
    ]
    return JsonResponse({"subjects": rows})


def serialize_questions(qs):
    return [{"id": q.id, "q": q.text, "options": q.options} for q in qs]


@require_GET
@login_required_json
def reveal_question(request, pk):
    question = get_object_or_404(Question, pk=pk)
    return JsonResponse(
        {
            "answer": question.answer,
            "explain": question.explain,
            "studyRef": study_reference(question),
        }
    )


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


@require_GET
@login_required_json
def chapters(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    catalog = CHAPTERS_BY_SUBJECT.get(slug, [])
    if catalog:
        rows = []
        for item in catalog:
            count = subject.questions.filter(chapter_slug=item["id"]).count()
            extra = {}
            if slug == "air-regulations" and item["id"] == "rules-air" and count >= 150:
                extra = {"sets": 5, "setSize": 30, "setDuration": 30}
            rows.append({**item, "count": count, "duration": max(10, count), **extra})
        hint = "One paper per chapter. Combined paper is every chapter together."
        if slug == "meteorology":
            hint = (
                "Original practice mapped to public DGCA Meteorology syllabus headings. "
                "I.C. Joshi is recommended reading for the same topics. "
                "These are not Joshi’s questions and not official DGCA papers."
            )
        elif slug == "air-regulations":
            hint = (
                "22 chapters matching the R.K. Bali Air Regulations contents list "
                "(16th ed. headings only). Large original banks per chapter — not copied "
                "from the book. Combined paper is a 50-question mix."
            )
        elif slug == "human-perf":
            hint = (
                "Chapters 23–26 from the same contents list (human performance). "
                "Original practice — not copied from R.K. Bali."
            )
        elif slug == "air-navigation":
            hint = (
                "35 chapters matching the R.K. Bali Air Navigation contents list "
                "(7th ed. 2025 headings only: general nav, instruments, radio nav). "
                "Original practice — not copied from the book. Sample papers in that book are not reproduced."
            )
        return JsonResponse(
            {
                "subject": subject.name,
                "subjectId": subject.slug,
                "chapters": rows,
                "combinedCount": subject.questions.count(),
                "combinedDuration": subject.duration,
                "hint": hint,
            }
        )
    return JsonResponse(
        {
            "subject": subject.name,
            "subjectId": subject.slug,
            "chapters": [],
            "combinedCount": subject.questions.count(),
            "combinedDuration": subject.duration,
        }
    )


@require_GET
@login_required_json
def paper(request, slug):
    if slug == "mixed":
        questions = list(Question.objects.select_related("subject").order_by("?")[:12])
        return JsonResponse(
            {
                "title": "Full DGCA mix",
                "subjectId": "mixed",
                "duration": 20,
                "questions": serialize_questions(questions),
            }
        )
    subject = get_object_or_404(Subject, slug=slug)
    chapter = request.GET.get("chapter") or ""
    questions = subject.questions.all()
    title = subject.name
    duration = subject.duration
    if chapter:
        questions = questions.filter(chapter_slug=chapter)
        match = chapter_meta(subject.slug, chapter)
        title = match["name"] if match else chapter
        questions = list(questions)
        if len(questions) > 50:
            questions = random.sample(questions, 50)
        duration = max(20, min(50, len(questions)))
    else:
        pool = list(questions)
        if slug in ("air-regulations", "meteorology", "air-navigation") and len(pool) > 50:
            questions = random.sample(pool, 50)
            duration = 50
        else:
            questions = pool
            if slug in ("air-regulations", "meteorology"):
                duration = max(subject.duration, min(90, max(duration, 20)))
    return JsonResponse(
        {
            "title": title,
            "subjectId": f"{subject.slug}:{chapter}" if chapter else subject.slug,
            "duration": duration,
            "questions": serialize_questions(questions),
        }
    )


@require_GET
@login_required_json
def chapter_set(request, chapter, num):
    if chapter != "rules-air":
        return error("Chapter sets are only ready for Rules of the Air.")
    if num < 1 or num > 5:
        return error("Choose a set from 1 to 5.")
    pool = list(
        Question.objects.filter(subject__slug="air-regulations", chapter_slug=chapter)
    )
    size = 30
    if len(pool) < size * 5:
        return error("Need 150 unique Rules of the Air questions for 5 non-overlapping sets.")
    rng = random.Random(5200)
    rng.shuffle(pool)
    start = (num - 1) * size
    picked = pool[start : start + size]
    match = next((c for c in AR_CHAPTERS if c["id"] == chapter), None)
    chapter_name = match["name"] if match else "Rules of the air"
    return JsonResponse(
        {
            "title": f"{chapter_name} · Set {num}",
            "subjectId": f"air-regulations:{chapter}:set-{num}",
            "duration": size,
            "questions": serialize_questions(picked),
        }
    )


@require_GET
@login_required_json
def mock_paper(request, num):
    if num < 1 or num > 10:
        return error("Choose a set from 1 to 10.")
    pool = list(Question.objects.select_related("subject"))
    rng = random.Random(1000 + num)
    rng.shuffle(pool)
    picked = pool[:50]
    if not picked:
        return error("No questions loaded yet. Run: python manage.py load_questions")
    return JsonResponse(
        {
            "title": f"Full syllabus set {num}",
            "subjectId": f"mock-{num}",
            "duration": 50,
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
        review.append(
            {
                "q": question.text,
                "options": question.options,
                "answer": question.answer,
                "chosen": chosen,
                "explain": question.explain,
                "studyRef": study_reference(question),
                "subject": question.subject.name,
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
