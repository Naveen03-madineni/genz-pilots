import hashlib
import json
import os
import secrets
import urllib.error
import urllib.request

from django.contrib.auth import get_user_model
from django.utils import timezone

from exams.models import DgcaEmailAccount, NoticeEmailLog, OfficialUpdate, Profile

DONE_STATUSES = {
    NoticeEmailLog.STATUS_SENT,
    NoticeEmailLog.STATUS_BASELINE,
    NoticeEmailLog.STATUS_UNSUBSCRIBED,
}


def notice_fingerprint(title, body, source_url, category):
    raw = f"{title}\n{body}\n{source_url}\n{category}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def email_sending_enabled():
    return bool(os.environ.get("RESEND_API_KEY", "").strip() and os.environ.get("DGCA_EMAIL_FROM", "").strip())


def email_account_for(user):
    account, created = DgcaEmailAccount.objects.get_or_create(
        user=user,
        defaults={"token": secrets.token_urlsafe(32), "subscribed": True},
    )
    if created or not account.token:
        if not account.token:
            account.token = secrets.token_urlsafe(32)
            account.save(update_fields=["token", "updated_at"])
    return account


def student_users():
    User = get_user_model()
    founder_ids = set(
        Profile.objects.filter(role=Profile.ROLE_FOUNDER).values_list("user_id", flat=True)
    )
    return (
        User.objects.filter(is_active=True)
        .exclude(id__in=founder_ids)
        .exclude(email="")
        .order_by("id")
    )


def baseline_existing_notices():
    students = list(student_users())
    created = 0
    for item in OfficialUpdate.objects.filter(is_official=True):
        fingerprint = item.content_fingerprint or notice_fingerprint(
            item.title, item.body, item.source_url, item.category
        )
        if item.content_fingerprint != fingerprint:
            item.content_fingerprint = fingerprint
            item.save(update_fields=["content_fingerprint"])
        if item.notify_email:
            continue
        for user in students:
            _log, was_created = NoticeEmailLog.objects.get_or_create(
                user=user,
                update=item,
                fingerprint=fingerprint,
                defaults={"status": NoticeEmailLog.STATUS_BASELINE},
            )
            if was_created:
                created += 1
    return created


def unsubscribe_url(account, request=None):
    path = f"/unsubscribe/dgca/{account.token}/"
    if request is None:
        return path
    return request.build_absolute_uri(path)


def send_resend_email(to_email, subject, html):
    api_key = os.environ.get("RESEND_API_KEY", "").strip()
    from_email = os.environ.get("DGCA_EMAIL_FROM", "").strip()
    payload = json.dumps(
        {
            "from": from_email,
            "to": [to_email],
            "subject": subject,
            "html": html,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        "https://api.resend.com/emails",
        data=payload,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        return 200 <= response.status < 300


def email_html(item, account, request=None):
    source = item.source_url or "https://pariksha.dgca.gov.in/home"
    checked = item.checked_on.isoformat() if item.checked_on else "not entered"
    return (
        f"<p>Genz Pilots found an official DGCA notice.</p>"
        f"<p><strong>{item.title}</strong></p>"
        f"<p>{item.get_category_display()}</p>"
        f"<p>Checked: {checked}</p>"
        f"<p><a href=\"{source}\">Open the official source</a></p>"
        f"<p><a href=\"{unsubscribe_url(account, request)}\">Unsubscribe from DGCA notice emails</a></p>"
    )


def process_dgca_emails(request=None):
    baseline_existing_notices()
    sending = email_sending_enabled()
    sent = 0
    pending = 0
    skipped = 0
    failed = 0
    students = list(student_users())
    for item in OfficialUpdate.objects.filter(is_official=True, notify_email=True):
        fingerprint = item.content_fingerprint or notice_fingerprint(
            item.title, item.body, item.source_url, item.category
        )
        for user in students:
            account = email_account_for(user)
            log, _created = NoticeEmailLog.objects.get_or_create(
                user=user,
                update=item,
                fingerprint=fingerprint,
                defaults={"status": NoticeEmailLog.STATUS_PENDING},
            )
            if log.status in DONE_STATUSES:
                skipped += 1
                continue
            if not account.subscribed:
                log.status = NoticeEmailLog.STATUS_UNSUBSCRIBED
                log.save(update_fields=["status"])
                skipped += 1
                continue
            if not sending:
                if log.status != NoticeEmailLog.STATUS_PENDING:
                    log.status = NoticeEmailLog.STATUS_PENDING
                    log.save(update_fields=["status"])
                pending += 1
                continue
            try:
                send_resend_email(
                    user.email,
                    f"DGCA notice: {item.title[:120]}",
                    email_html(item, account, request),
                )
            except (urllib.error.URLError, TimeoutError, OSError):
                log.status = NoticeEmailLog.STATUS_FAILED
                log.save(update_fields=["status"])
                failed += 1
                continue
            log.status = NoticeEmailLog.STATUS_SENT
            log.sent_at = timezone.now()
            log.save(update_fields=["status", "sent_at"])
            sent += 1
    return {
        "emailSendingEnabled": sending,
        "emailsSent": sent,
        "emailsPending": pending,
        "emailsSkipped": skipped,
        "emailsFailed": failed,
    }
