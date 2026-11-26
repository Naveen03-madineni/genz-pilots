"""Independent question-bank audit. Never writes Question.text/options/answer/explain."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from difflib import SequenceMatcher
from hashlib import sha1

from django.conf import settings
from django.utils.timezone import now

from exams.models import AuditResult, AuditRun, Question

SOLVE_SCHEMA = """Return ONLY JSON with keys:
chosen: integer 0-3 or null if unsolvable
cannot_solve: boolean
confidence: number 0 to 1
reasoning: short string
references: array of {title, cite} using public ICAO Annex / PANS / DGCA CAR / Aircraft Rules 1937 / AIP India only
ambiguous: boolean
outdated_risk: boolean
outdated_note: string
"""

VERIFY_SCHEMA = """Return ONLY JSON with keys:
explanation_ok: boolean
stored_matches_independent: boolean
issues: array of short strings
references: array of {title, cite}
confidence: number 0 to 1
outdated: boolean
ambiguous: boolean
"""

CITE_HINT = re.compile(
    r"annex\s*\d+|doc\s*\d+|pans|car\s|aircraft rules|rule\s*\d+|aip|icao|dgca|qnh|qfe|sarps",
    re.I,
)


def normalize_stem(text: str) -> str:
    t = (text or "").lower()
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"[^\w\s°%/.-]", "", t)
    return t.strip()


def stem_hash(text: str) -> str:
    return sha1(normalize_stem(text).encode("utf-8")).hexdigest()


def find_duplicates(questions: list[Question]) -> dict[int, int]:
    """Map question.id -> earlier question.id if duplicate/near-duplicate."""
    seen_hash: dict[str, int] = {}
    by_prefix: dict[str, list[tuple[int, str]]] = {}
    dup: dict[int, int] = {}
    for q in questions:
        n = normalize_stem(q.text)
        h = sha1(n.encode("utf-8")).hexdigest()
        if h in seen_hash:
            dup[q.id] = seen_hash[h]
            continue
        prefix = n[:32]
        near = None
        for oid, onorm in by_prefix.get(prefix, []):
            if SequenceMatcher(None, n, onorm).ratio() >= 0.92:
                near = oid
                break
        if near:
            dup[q.id] = near
        else:
            seen_hash[h] = q.id
            by_prefix.setdefault(prefix, []).append((q.id, n))
    return dup


def _provider() -> tuple[str, str, str]:
    forced = getattr(settings, "AUDIT_PROVIDER", "") or ""
    openai_key = getattr(settings, "OPENAI_API_KEY", "") or ""
    anthropic_key = getattr(settings, "ANTHROPIC_API_KEY", "") or ""
    model = getattr(settings, "AUDIT_MODEL", "") or ""
    if forced == "openai" or (not forced and openai_key):
        return "openai", openai_key, model or "gpt-4.1-mini"
    if forced == "anthropic" or (not forced and anthropic_key):
        return "anthropic", anthropic_key, model or "claude-sonnet-4-5"
    return "", "", ""


def llm_configured() -> bool:
    return bool(_provider()[0])


def _chat(system: str, user: str) -> dict:
    kind, key, model = _provider()
    if not kind:
        raise RuntimeError("No OPENAI_API_KEY or ANTHROPIC_API_KEY set.")
    if kind == "openai":
        body = json.dumps(
            {
                "model": model,
                "temperature": 0,
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
            }
        ).encode()
        req = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=body,
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            payload = json.loads(resp.read().decode())
        raw = payload["choices"][0]["message"]["content"]
        return _parse_json(raw)
    body = json.dumps(
        {
            "model": model,
            "max_tokens": 1200,
            "temperature": 0,
            "system": system,
            "messages": [{"role": "user", "content": user}],
        }
    ).encode()
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=body,
        headers={
            "x-api-key": key,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=90) as resp:
        payload = json.loads(resp.read().decode())
    raw = "".join(b.get("text", "") for b in payload.get("content", []) if b.get("type") == "text")
    return _parse_json(raw)


def _parse_json(raw: str) -> dict:
    text = (raw or "").strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?", "", text)
        text = re.sub(r"```$", "", text).strip()
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, re.S)
        if not match:
            return {}
        try:
            data = json.loads(match.group(0))
            return data if isinstance(data, dict) else {}
        except json.JSONDecodeError:
            return {}


def _options_block(options) -> str:
    lines = []
    for i, opt in enumerate(options or []):
        lines.append(f"{i}. {opt}")
    return "\n".join(lines)


def _cite_ok(refs) -> bool:
    if not isinstance(refs, list) or not refs:
        return False
    blob = json.dumps(refs)
    return bool(CITE_HINT.search(blob))


def decide_status(solve: dict, verify: dict | None, stored: int) -> tuple[str, bool, list, float]:
    """Return status, evidence_ok, issues, confidence. Never Verified without evidence."""
    issues = []
    chosen = solve.get("chosen")
    try:
        chosen_i = int(chosen) if chosen is not None and chosen != "" else None
    except (TypeError, ValueError):
        chosen_i = None
    conf = float(solve.get("confidence") or 0)
    if verify:
        conf = min(conf, float(verify.get("confidence") or conf))
        issues.extend(verify.get("issues") or [])
    if solve.get("cannot_solve") or chosen_i not in (0, 1, 2, 3):
        issues.append("Model could not independently solve.")
        return AuditResult.STATUS_EXPERT, False, issues, conf
    if solve.get("ambiguous") or (verify and verify.get("ambiguous")):
        issues.append("Stem or options are ambiguous.")
        return AuditResult.STATUS_EXPERT, False, issues, conf
    outdated = bool(solve.get("outdated_risk") or (verify and verify.get("outdated")))
    if outdated:
        issues.append(solve.get("outdated_note") or "Possibly outdated regulation or figure.")
        return AuditResult.STATUS_OUTDATED, False, issues, conf
    if chosen_i != stored:
        issues.append(f"Independent choice {chosen_i} != stored {stored}.")
        return AuditResult.STATUS_INCORRECT, False, issues, conf
    refs = list(solve.get("references") or [])
    if verify:
        refs.extend(verify.get("references") or [])
    min_conf = float(getattr(settings, "AUDIT_VERIFY_MIN_CONFIDENCE", 0.85))
    expl_ok = True if not verify else bool(verify.get("explanation_ok"))
    if verify and verify.get("stored_matches_independent") is False:
        issues.append("Verifier says stored key does not match independent solution.")
        return AuditResult.STATUS_INCORRECT, False, issues, conf
    if not expl_ok:
        issues.append("Stored explanation not supported.")
        return AuditResult.STATUS_EXPERT, False, issues, conf
    if not _cite_ok(refs) or conf < min_conf:
        issues.append("Insufficient public citation or confidence for Verified.")
        return AuditResult.STATUS_EXPERT, False, issues, conf
    return AuditResult.STATUS_VERIFIED, True, issues, conf


def snapshot_fields(q: Question) -> dict:
    return {
        "frozen_text": q.text,
        "frozen_options": q.options,
        "frozen_answer": q.answer,
        "frozen_explain": q.explain or "",
        "subject_slug": q.subject.slug if q.subject_id else "",
        "chapter_slug": q.chapter_slug or "",
    }


def structural_issues(q: Question) -> list[str]:
    issues = []
    options = list(q.options or [])
    if len(options) != 4:
        issues.append("Need exactly four options.")
    if any(not str(opt or "").strip() for opt in options):
        issues.append("An option is empty.")
    if q.answer not in (0, 1, 2, 3):
        issues.append("Stored answer is not A–D.")
    if not str(q.text or "").strip():
        issues.append("Question text is empty.")
    if not str(q.explain or "").strip():
        issues.append("Explanation is empty.")
    return issues


def audit_one(q: Question, duplicate_of: int | None, use_llm: bool) -> dict:
    snap = snapshot_fields(q)
    if duplicate_of:
        return {
            **snap,
            "independent_answer": None,
            "status": AuditResult.STATUS_DUPLICATE,
            "confidence": 1,
            "evidence_ok": False,
            "reasoning": f"Near-duplicate of question id {duplicate_of}.",
            "references": [],
            "issues": ["duplicate"],
            "duplicate_of_id": duplicate_of,
        }
    shape = structural_issues(q)
    if shape:
        return {
            **snap,
            "independent_answer": None,
            "status": AuditResult.STATUS_EXPERT,
            "confidence": 0,
            "evidence_ok": False,
            "reasoning": "Structural check failed before AI solve.",
            "references": [],
            "issues": shape,
            "duplicate_of_id": None,
        }
    if not use_llm:
        return {
            **snap,
            "independent_answer": None,
            "status": AuditResult.STATUS_EXPERT,
            "confidence": 0,
            "evidence_ok": False,
            "reasoning": "No LLM key configured; not independently solved.",
            "references": [],
            "issues": ["skipped_no_llm"],
            "duplicate_of_id": None,
        }
    solve_user = (
        "Independently solve this DGCA-style aviation MCQ. Do not assume any stored key.\n"
        f"Question: {q.text}\nOptions:\n{_options_block(q.options)}\n"
        f"{SOLVE_SCHEMA}"
    )
    try:
        solve = _chat(
            "You are an independent aviation examiner. Use only public ICAO/DGCA/AIP knowledge. "
            "Never invent a precise Indian rule number if unsure. If unsure, cannot_solve=true.",
            solve_user,
        )
    except (urllib.error.URLError, TimeoutError, RuntimeError, json.JSONDecodeError, KeyError) as exc:
        return {
            **snap,
            "independent_answer": None,
            "status": AuditResult.STATUS_EXPERT,
            "confidence": 0,
            "evidence_ok": False,
            "reasoning": f"AI solve failed: {type(exc).__name__}.",
            "references": [],
            "issues": ["llm_error"],
            "duplicate_of_id": None,
        }
    letters = {0: "A", 1: "B", 2: "C", 3: "D"}
    stored = int(q.answer)
    verify_user = (
        "Compare your independent solution to the stored bank. The stored key is NOT authority.\n"
        f"Question: {q.text}\nOptions:\n{_options_block(q.options)}\n"
        f"Your chosen index: {solve.get('chosen')}\n"
        f"Stored index: {stored} ({letters.get(stored, stored)})\n"
        f"Stored explanation: {q.explain}\n"
        f"{VERIFY_SCHEMA}"
    )
    try:
        verify = _chat(
            "You verify MCQs against public ICAO Annexes, PANS-ATM, DGCA CARs, Aircraft Rules 1937. "
            "Do not treat R.K. Bali or I.C. Joshi as an answer key.",
            verify_user,
        )
    except (urllib.error.URLError, TimeoutError, RuntimeError, json.JSONDecodeError, KeyError):
        verify = {}
    status, evidence_ok, issues, conf = decide_status(solve, verify, stored)
    try:
        ind = int(solve["chosen"]) if solve.get("chosen") is not None else None
    except (TypeError, ValueError):
        ind = None
    refs = list(solve.get("references") or []) + list((verify or {}).get("references") or [])
    return {
        **snap,
        "independent_answer": ind if ind in (0, 1, 2, 3) else None,
        "status": status,
        "confidence": conf,
        "evidence_ok": evidence_ok,
        "reasoning": (solve.get("reasoning") or "") + ((" | " + json.dumps(verify.get("issues"))) if verify else ""),
        "references": refs,
        "issues": issues,
        "duplicate_of_id": None,
    }


def unaudited_queryset(subject_slug: str = ""):
    audited_ids = AuditResult.objects.exclude(question_id=None).values_list("question_id", flat=True)
    qs = Question.objects.select_related("subject").exclude(id__in=audited_ids).order_by("id")
    if subject_slug:
        qs = qs.filter(subject__slug=subject_slug)
    return qs


def run_audit_batch(*, batch_size: int, started_by=None, subject_slug: str = "", duplicates_only: bool = False) -> AuditRun:
    batch_size = max(1, min(int(batch_size), 100))
    kind, _, model = _provider()
    use_llm = bool(kind) and not duplicates_only
    run = AuditRun.objects.create(
        started_by=started_by,
        batch_size=batch_size,
        provider=kind or "none",
        model_name=model if use_llm else "duplicates-only",
        status=AuditRun.STATUS_RUNNING,
    )
    try:
        pool = list(unaudited_queryset(subject_slug)[:batch_size])
        if not pool:
            run.status = AuditRun.STATUS_DONE
            run.finished_at = now()
            run.note = "No unaudited questions left."
            run.counts = {}
            run.save()
            return run
        all_for_dup = list(Question.objects.select_related("subject").order_by("id"))
        dup_map = find_duplicates(all_for_dup)
        counts: dict[str, int] = {}
        for q in pool:
            payload = audit_one(q, dup_map.get(q.id), use_llm)
            AuditResult.objects.create(run=run, question=q, **payload)
            counts[payload["status"]] = counts.get(payload["status"], 0) + 1
            run.processed += 1
            run.counts = counts
            run.save(update_fields=["processed", "counts"])
        run.status = AuditRun.STATUS_DONE
        run.finished_at = now()
        run.save()
    except Exception as exc:
        run.status = AuditRun.STATUS_FAILED
        run.finished_at = now()
        run.note = str(exc)[:2000]
        run.save()
        raise
    return run
