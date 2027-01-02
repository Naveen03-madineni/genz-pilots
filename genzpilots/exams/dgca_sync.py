import re
import ssl
import urllib.request
from datetime import timedelta
from html import unescape

from django.utils import timezone
from django.utils.dateparse import parse_datetime

from exams.dgca_email import notice_fingerprint, process_dgca_emails
from exams.models import ContentRelease, OfficialUpdate, UpdateSeen

PARIKSHA_HOME = "https://pariksha.dgca.gov.in/home"
EXAM_CALENDAR_KEY = "exam-calendar-2026"
SYNC_KEY = "dgca_sync"
SYNC_EVERY = timedelta(minutes=15)
CALENDAR_FALLBACK = (
    "Official DGCA Programme of Examinations - 2026 is published on the Pariksha portal. "
    "Open the source link to read the official exam dates. "
    "DGCA says those dates are tentative. Candidates are advised to check the Pariksha notice board."
)


def classify_notice(title):
    text = title.lower()
    if "result" in text:
        return OfficialUpdate.CATEGORY_RESULT
    if "application" in text or "computer number" in text:
        return OfficialUpdate.CATEGORY_APPLICATION
    if any(word in text for word in ("admit", "venue", "instruction", "calendar", "schedule", "exam")):
        return OfficialUpdate.CATEGORY_EXAM
    return OfficialUpdate.CATEGORY_ANNOUNCEMENT


def ssl_context():
    try:
        import certifi

        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def fetch_bytes(url):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "GenzPilots/1.0 (student exam updates)"},
    )
    with urllib.request.urlopen(request, timeout=25, context=ssl_context()) as response:
        return response.read()


def fetch_pariksha_home():
    return fetch_bytes(PARIKSHA_HOME).decode("utf-8", "replace")


def calendar_link(html):
    match = re.search(
        r'href="([^"]*PDFViewer\.jsp\?pdf=[A-Fa-f0-9]+)"[^>]*>\s*Exam Calendar 2026',
        html,
        flags=re.IGNORECASE,
    )
    if not match:
        return "", ""
    href = match.group(1).replace("/../", "/")
    if href.startswith("http"):
        url = href
    else:
        url = "https://pariksha.dgca.gov.in" + (href if href.startswith("/") else "/" + href)
    pdf_id = url.rsplit("=", 1)[-1]
    return url, pdf_id


def calendar_body_from_pdf(pdf_bytes):
    try:
        from io import BytesIO

        from pypdf import PdfReader

        text = "\n".join((page.extract_text() or "") for page in PdfReader(BytesIO(pdf_bytes)).pages)
    except Exception:
        return ""
    english = text.split("Director-General of Civil Aviation")[0]
    lines = [re.sub(r"\s+", " ", line).strip() for line in english.splitlines()]
    lines = [line for line in lines if line]
    if not lines:
        return ""
    body = " ".join(lines)
    if "Director-General of Civil Aviation" in text:
        body += " Director-General of Civil Aviation"
    if "tentative" not in body.lower():
        body += " Candidates are advised to check the Pariksha notice board for the latest information."
    return body[:4000]


def parse_pilot_notices(html):
    block = re.search(
        r"NOTICE BOARD-PILOT.*?</marquee>",
        html,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if not block:
        return []
    notices = []
    for href, title in re.findall(
        r'<a href="(/PDFViewer\.jsp\?pdf=[A-Fa-f0-9]+)"[^>]*>.*?<font[^>]*>(.*?)</font>',
        block.group(0),
        flags=re.IGNORECASE | re.DOTALL,
    ):
        clean = re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", "", title))).strip()
        if not clean:
            continue
        pdf_id = href.rsplit("=", 1)[-1]
        notices.append(
            {
                "source_key": f"pariksha-{pdf_id}",
                "title": clean[:180],
                "source_url": "https://pariksha.dgca.gov.in" + href,
            }
        )
    return notices


def upsert_update(source_key, title, body, category, source_url):
    today = timezone.localdate()
    existing = OfficialUpdate.objects.filter(source_key=source_key).first()
    changed = bool(
        existing
        and (
            existing.title != title
            or existing.body != body
            or existing.source_url != source_url
            or existing.category != category
        )
    )
    fingerprint = notice_fingerprint(title, body, source_url, category)
    created_flag = existing is None
    item, created = OfficialUpdate.objects.update_or_create(
        source_key=source_key,
        defaults={
            "title": title,
            "body": body,
            "category": category,
            "source_name": "DGCA Pariksha",
            "source_url": source_url,
            "content_fingerprint": fingerprint,
            "checked_on": today,
            "is_official": True,
            "notify_email": True if (created_flag or changed) else existing.notify_email,
        },
    )
    if created or changed:
        UpdateSeen.objects.filter(update=item).delete()
        return item, True
    if not item.content_fingerprint:
        item.content_fingerprint = fingerprint
        item.save(update_fields=["content_fingerprint"])
    return item, False


def sync_dgca_updates(force=False):
    current = ContentRelease.objects.filter(key=SYNC_KEY).first()
    if current and not force:
        last = parse_datetime(current.revision)
        if last and timezone.now() - last < SYNC_EVERY:
            email_result = process_dgca_emails()
            return {"synced": False, "reason": "fresh", "new": 0, **email_result}
    html = fetch_pariksha_home()
    notices = parse_pilot_notices(html)
    new_count = 0
    calendar_url, _calendar_id = calendar_link(html)
    calendar_body = CALENDAR_FALLBACK
    if calendar_url:
        try:
            extracted = calendar_body_from_pdf(fetch_bytes(calendar_url))
            if extracted:
                calendar_body = extracted
        except Exception:
            calendar_body = CALENDAR_FALLBACK
        _item, is_new = upsert_update(
            EXAM_CALENDAR_KEY,
            "DGCA Programme of Examinations - 2026",
            calendar_body,
            OfficialUpdate.CATEGORY_EXAM,
            calendar_url,
        )
        if is_new:
            new_count += 1
    for item in notices:
        _row, is_new = upsert_update(
            item["source_key"],
            item["title"],
            (
                "This notice is published on the official DGCA Pariksha pilot notice board. "
                "Open the source link to read the full official notice. "
                "Genz Pilots does not change the official notice text."
            ),
            classify_notice(item["title"]),
            item["source_url"],
        )
        if is_new:
            new_count += 1
    ContentRelease.objects.update_or_create(
        key=SYNC_KEY,
        defaults={"revision": timezone.now().isoformat()},
    )
    email_result = process_dgca_emails()
    return {
        "synced": True,
        "notices": len(notices),
        "new": new_count,
        **email_result,
    }


def sync_dgca_updates_if_stale():
    try:
        return sync_dgca_updates(force=False)
    except Exception as exc:
        return {"synced": False, "reason": str(exc), "new": 0}
