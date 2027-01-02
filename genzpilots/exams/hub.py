import hmac
from urllib.parse import urlparse

from django.conf import settings
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.utils.dateparse import parse_date, parse_datetime
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from exams.models import (
    Appointment,
    DgcaEmailAccount,
    FlyingSchool,
    OfficialUpdate,
    PilotProfile,
    PilotSlot,
    SchoolReport,
    UpdatePreference,
    UpdateSeen,
)
from exams.dgca_email import email_account_for, email_sending_enabled
from exams.dgca_sync import sync_dgca_updates, sync_dgca_updates_if_stale
from exams.views import error, founder_required, login_required_json, parse_json

OFFICIAL_HOSTS = {
    "dgca.gov.in",
    "www.dgca.gov.in",
    "dgca.nic.in",
    "www.dgca.nic.in",
    "pariksha.dgca.gov.in",
    "www.pariksha.dgca.gov.in",
}
CATEGORY_PREF = {
    OfficialUpdate.CATEGORY_EXAM: "exam_schedule",
    OfficialUpdate.CATEGORY_APPLICATION: "application",
    OfficialUpdate.CATEGORY_RESULT: "result",
    OfficialUpdate.CATEGORY_ANNOUNCEMENT: "announcement",
    OfficialUpdate.CATEGORY_TRAINING: "training",
}


def official_source(url):
    host = (urlparse(url or "").hostname or "").lower()
    return host in OFFICIAL_HOSTS


def preference_for(user):
    pref, _created = UpdatePreference.objects.get_or_create(user=user)
    return pref


def update_payload(item, seen_ids=None):
    seen_ids = seen_ids or set()
    return {
        "id": item.id,
        "title": item.title,
        "body": item.body,
        "category": item.category,
        "categoryLabel": item.get_category_display(),
        "sourceName": item.source_name,
        "sourceUrl": item.source_url,
        "publishedOn": item.published_on.isoformat() if item.published_on else "",
        "checkedOn": item.checked_on.isoformat() if item.checked_on else "",
        "isOfficial": bool(item.is_official and official_source(item.source_url)),
        "seen": item.id in seen_ids,
    }


def school_payload(item):
    data = {
        "id": item.id,
        "name": item.name,
        "city": item.city,
        "state": item.state,
        "country": item.country,
        "website": item.website,
        "contactPhone": item.contact_phone,
        "contactEmail": item.contact_email,
        "trainingDetails": item.training_details,
        "lastChecked": item.last_checked.isoformat() if item.last_checked else "",
    }
    if item.fees_note.strip():
        data["feesNote"] = item.fees_note
    if item.facilities_note.strip():
        data["facilitiesNote"] = item.facilities_note
    if item.fleet_note.strip():
        data["fleetNote"] = item.fleet_note
    return data


def slot_payload(slot):
    return {
        "id": slot.id,
        "startsAt": timezone.localtime(slot.starts_at).strftime("%d/%m/%Y, %I:%M %p"),
        "endsAt": timezone.localtime(slot.ends_at).strftime("%d/%m/%Y, %I:%M %p"),
        "isOpen": slot.is_open,
    }


def pilot_payload(item, with_slots=False):
    data = {
        "id": item.id,
        "displayName": item.display_name,
        "experience": item.experience,
        "qualifications": item.qualifications,
        "expertise": item.expertise,
        "verified": bool(item.verified),
    }
    if with_slots:
        data["slots"] = [
            slot_payload(slot)
            for slot in item.slots.filter(is_open=True, starts_at__gte=timezone.now())
        ]
    return data


def appointment_payload(item):
    return {
        "id": item.id,
        "pilotName": item.pilot.display_name,
        "pilotVerified": bool(item.pilot.verified),
        "startsAt": timezone.localtime(item.slot.starts_at).strftime("%d/%m/%Y, %I:%M %p"),
        "status": item.status,
        "note": item.student_note,
    }


@require_GET
def updates_list(request):
    sync_dgca_updates_if_stale()
    rows = OfficialUpdate.objects.all()
    seen_ids = set()
    unread = 0
    if request.user.is_authenticated:
        pref = preference_for(request.user)
        allowed = [key for key, field in CATEGORY_PREF.items() if getattr(pref, field)]
        rows = rows.filter(Q(is_official=True) | Q(category__in=allowed))
        seen_ids = set(
            UpdateSeen.objects.filter(user=request.user).values_list("update_id", flat=True)
        )
        unread = rows.exclude(id__in=seen_ids).count()
    return JsonResponse(
        {
            "updates": [update_payload(item, seen_ids) for item in rows],
            "unread": unread,
            "officialSource": "https://pariksha.dgca.gov.in/home",
        }
    )


@require_http_methods(["GET", "POST"])
@login_required_json
def update_preferences(request):
    pref = preference_for(request.user)
    if request.method == "POST":
        data = parse_json(request)
        if data is None:
            return error("Invalid JSON.")
        for field in CATEGORY_PREF.values():
            if field in data:
                setattr(pref, field, bool(data.get(field)))
        pref.save()
    return JsonResponse({field: getattr(pref, field) for field in CATEGORY_PREF.values()})


@require_POST
@login_required_json
def update_seen(request, pk):
    item = get_object_or_404(OfficialUpdate, pk=pk)
    UpdateSeen.objects.get_or_create(user=request.user, update=item)
    return JsonResponse({"ok": True})


def _check_token_ok(request):
    expected = getattr(settings, "DGCA_CHECK_TOKEN", "") or ""
    given = (request.headers.get("X-DGCA-Check-Token") or "").strip()
    if not expected or not given:
        return False
    return hmac.compare_digest(given, expected)


@csrf_exempt
@require_POST
def dgca_check(request):
    expected = getattr(settings, "DGCA_CHECK_TOKEN", "") or ""
    if not expected:
        return error("DGCA check token is not configured.", status=503)
    if not _check_token_ok(request):
        return error("Invalid DGCA check token.", status=401)
    try:
        result = sync_dgca_updates(force=True)
    except Exception as exc:
        return error(f"DGCA check failed: {exc}", status=502)
    return JsonResponse(
        {
            "ok": True,
            "synced": bool(result.get("synced")),
            "notices": result.get("notices", 0),
            "new": result.get("new", 0),
            "emailSendingEnabled": bool(result.get("emailSendingEnabled")),
            "emailsSent": result.get("emailsSent", 0),
            "emailsPending": result.get("emailsPending", 0),
            "emailsSkipped": result.get("emailsSkipped", 0),
            "emailsFailed": result.get("emailsFailed", 0),
        }
    )


@require_http_methods(["GET", "POST"])
@login_required_json
def dgca_email_subscription(request):
    account = email_account_for(request.user)
    if request.method == "POST":
        data = parse_json(request)
        if data is None:
            return error("Invalid JSON.")
        if "subscribed" in data:
            account.subscribed = bool(data.get("subscribed"))
            account.save(update_fields=["subscribed", "updated_at"])
    return JsonResponse(
        {
            "subscribed": bool(account.subscribed),
            "emailSendingEnabled": email_sending_enabled(),
        }
    )


@require_GET
def unsubscribe_dgca_email(request, token):
    account = DgcaEmailAccount.objects.filter(token=token).select_related("user").first()
    if account is None:
        return HttpResponse(
            "<!DOCTYPE html><html><body><h1>Unsubscribe link not found</h1>"
            "<p>This DGCA email link is not valid.</p></body></html>",
            status=404,
        )
    if account.subscribed:
        account.subscribed = False
        account.save(update_fields=["subscribed", "updated_at"])
        message = "DGCA notice emails are now off for this account. In-app DGCA alerts stay available."
    else:
        message = "DGCA notice emails are already off for this account. In-app DGCA alerts stay available."
    return HttpResponse(
        "<!DOCTYPE html><html><head><meta charset='utf-8'><title>DGCA email unsubscribe</title></head>"
        "<body style='font-family:sans-serif;max-width:640px;margin:40px auto;padding:0 16px'>"
        "<h1>Genz Pilots</h1>"
        f"<p>{message}</p>"
        "<p><a href='/'>Back to Genz Pilots</a></p>"
        "</body></html>"
    )


@require_POST
@founder_required
def studio_update_create(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    title = str(data.get("title") or "").strip()
    body = str(data.get("body") or "").strip()
    category = str(data.get("category") or "").strip()
    source_url = str(data.get("sourceUrl") or "").strip()
    source_name = str(data.get("sourceName") or "").strip()
    wants_official = bool(data.get("isOfficial"))
    if len(title) < 4 or len(body) < 8:
        return error("Enter a title and the update text.")
    if category not in CATEGORY_PREF:
        return error("Choose a valid update category.")
    if wants_official and not official_source(source_url):
        return error("An update can be marked official only with a DGCA or Pariksha source link.")
    item = OfficialUpdate.objects.create(
        title=title,
        body=body,
        category=category,
        source_name=source_name or ("DGCA" if official_source(source_url) else ""),
        source_url=source_url,
        published_on=parse_date(str(data.get("publishedOn") or "")) or None,
        checked_on=parse_date(str(data.get("checkedOn") or "")) or timezone.localdate(),
        is_official=wants_official,
        created_by=request.user,
    )
    return JsonResponse(update_payload(item))


@require_GET
def schools_list(request):
    query = str(request.GET.get("q") or "").strip()
    country = str(request.GET.get("country") or "").strip()
    rows = FlyingSchool.objects.filter(is_published=True)
    if country:
        rows = rows.filter(country__iexact=country)
    if query:
        rows = rows.filter(
            Q(name__icontains=query)
            | Q(city__icontains=query)
            | Q(state__icontains=query)
            | Q(training_details__icontains=query)
        )
    return JsonResponse(
        {
            "schools": [school_payload(item) for item in rows],
            "rankingNote": "This directory does not rank schools and does not claim that any school is best.",
        }
    )


@require_POST
def school_report(request, pk):
    school = get_object_or_404(FlyingSchool, pk=pk, is_published=True)
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    message = str(data.get("message") or "").strip()
    if len(message) < 8:
        return error("Describe what looks outdated.")
    SchoolReport.objects.create(
        school=school,
        user=request.user if request.user.is_authenticated else None,
        message=message,
    )
    return JsonResponse({"ok": True})


@require_POST
@founder_required
def studio_school_create(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    name = str(data.get("name") or "").strip()
    city = str(data.get("city") or "").strip()
    if len(name) < 3 or len(city) < 2:
        return error("Enter the school name and city.")
    item = FlyingSchool.objects.create(
        name=name,
        city=city,
        state=str(data.get("state") or "").strip(),
        country=str(data.get("country") or "India").strip() or "India",
        website=str(data.get("website") or "").strip(),
        contact_phone=str(data.get("contactPhone") or "").strip(),
        contact_email=str(data.get("contactEmail") or "").strip(),
        training_details=str(data.get("trainingDetails") or "").strip(),
        fees_note=str(data.get("feesNote") or "").strip(),
        facilities_note=str(data.get("facilitiesNote") or "").strip(),
        fleet_note=str(data.get("fleetNote") or "").strip(),
        last_checked=parse_date(str(data.get("lastChecked") or "")) or timezone.localdate(),
        is_published=True,
    )
    return JsonResponse(school_payload(item))


@require_GET
def pilots_list(request):
    query = str(request.GET.get("q") or "").strip()
    rows = PilotProfile.objects.filter(is_published=True)
    if query:
        rows = rows.filter(
            Q(display_name__icontains=query)
            | Q(expertise__icontains=query)
            | Q(qualifications__icontains=query)
        )
    return JsonResponse({"pilots": [pilot_payload(item, with_slots=True) for item in rows]})


@require_POST
@login_required_json
def pilot_book(request, pk):
    pilot = get_object_or_404(PilotProfile, pk=pk, is_published=True)
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    slot = get_object_or_404(PilotSlot, pk=data.get("slotId"), pilot=pilot, is_open=True)
    if slot.starts_at < timezone.now():
        return error("That slot has already started.")
    if Appointment.objects.filter(slot=slot).exclude(status=Appointment.STATUS_CANCELLED).exists():
        return error("That slot is already requested.")
    item = Appointment.objects.create(
        student=request.user,
        pilot=pilot,
        slot=slot,
        student_note=str(data.get("note") or "").strip()[:240],
    )
    slot.is_open = False
    slot.save(update_fields=["is_open"])
    return JsonResponse(appointment_payload(item))


@require_GET
@login_required_json
def my_appointments(request):
    rows = Appointment.objects.filter(student=request.user).select_related("pilot", "slot")
    return JsonResponse({"appointments": [appointment_payload(item) for item in rows]})


@require_POST
@login_required_json
def appointment_cancel(request, pk):
    item = get_object_or_404(Appointment, pk=pk, student=request.user)
    if item.status in {Appointment.STATUS_CANCELLED, Appointment.STATUS_COMPLETED}:
        return error("This booking cannot be cancelled.")
    item.status = Appointment.STATUS_CANCELLED
    item.save(update_fields=["status"])
    item.slot.is_open = True
    item.slot.save(update_fields=["is_open"])
    return JsonResponse(appointment_payload(item))


@require_POST
@founder_required
def studio_pilot_create(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    name = str(data.get("displayName") or "").strip()
    if len(name) < 3:
        return error("Enter the pilot name.")
    item = PilotProfile.objects.create(
        display_name=name,
        experience=str(data.get("experience") or "").strip(),
        qualifications=str(data.get("qualifications") or "").strip(),
        expertise=str(data.get("expertise") or "").strip(),
        verified=False,
        is_published=True,
    )
    return JsonResponse(pilot_payload(item, with_slots=True))


@require_POST
@founder_required
def studio_pilot_verify(request, pk):
    item = get_object_or_404(PilotProfile, pk=pk)
    data = parse_json(request) or {}
    item.verified = bool(data.get("verified"))
    item.save(update_fields=["verified"])
    return JsonResponse(pilot_payload(item, with_slots=True))


@require_POST
@founder_required
def studio_slot_create(request):
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    pilot = get_object_or_404(PilotProfile, pk=data.get("pilotId"))
    starts = parse_datetime(str(data.get("startsAt") or ""))
    ends = parse_datetime(str(data.get("endsAt") or ""))
    if starts is None or ends is None:
        return error("Enter slot start and end times.")
    if timezone.is_naive(starts):
        starts = timezone.make_aware(starts, timezone.get_current_timezone())
    if timezone.is_naive(ends):
        ends = timezone.make_aware(ends, timezone.get_current_timezone())
    if ends <= starts:
        return error("Slot end must be after the start.")
    slot = PilotSlot.objects.create(pilot=pilot, starts_at=starts, ends_at=ends, is_open=True)
    return JsonResponse(slot_payload(slot))


@require_GET
@founder_required
def studio_appointments(request):
    rows = Appointment.objects.select_related("pilot", "slot", "student")
    payload = []
    for item in rows:
        row = appointment_payload(item)
        row["studentName"] = getattr(getattr(item.student, "profile", None), "name", "") or item.student.email
        payload.append(row)
    return JsonResponse({"appointments": payload})


@require_POST
@founder_required
def studio_appointment_status(request, pk):
    item = get_object_or_404(Appointment, pk=pk)
    data = parse_json(request)
    if data is None:
        return error("Invalid JSON.")
    status = str(data.get("status") or "").strip()
    if status not in {choice[0] for choice in Appointment.STATUS_CHOICES}:
        return error("Choose a valid booking status.")
    item.status = status
    item.save(update_fields=["status"])
    item.slot.is_open = status == Appointment.STATUS_CANCELLED
    item.slot.save(update_fields=["is_open"])
    return JsonResponse(appointment_payload(item))
