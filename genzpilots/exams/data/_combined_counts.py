from exams.models import AuditResult, Question, Subject

for s in Subject.objects.all():
    qs = s.questions.all()
    total = qs.count()
    matched = qs.filter(source_note__contains="chapter-match").count()
    verified = qs.filter(audit_results__status=AuditResult.STATUS_VERIFIED).distinct().count()
    print(f"{s.slug} total={total} chapter-match={matched} audit-verified={verified}")
