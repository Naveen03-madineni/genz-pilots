from django.core.management.base import BaseCommand

from exams.audit_engine import llm_configured, run_audit_batch, unaudited_queryset


class Command(BaseCommand):
    help = "Audit up to 100 questions independently. Never overwrites question text or answers."

    def add_arguments(self, parser):
        parser.add_argument("--batch-size", type=int, default=100)
        parser.add_argument("--subject", default="", help="Subject slug, e.g. air-regulations")
        parser.add_argument(
            "--duplicates-only",
            action="store_true",
            help="Skip LLM; mark duplicates and leave others as needs_expert_review.",
        )
        parser.add_argument("--dry-run", action="store_true", help="Print how many would be audited; write nothing.")

    def handle(self, *args, **options):
        size = min(max(options["batch_size"], 1), 100)
        remaining = unaudited_queryset(options["subject"]).count()
        self.stdout.write(f"Unaudited questions: {remaining}. Batch size: {size}.")
        if options["dry_run"]:
            self.stdout.write("Dry run: no rows written.")
            return
        if not options["duplicates_only"] and not llm_configured():
            self.stderr.write(
                "Set OPENAI_API_KEY or ANTHROPIC_API_KEY, or pass --duplicates-only."
            )
            return
        run = run_audit_batch(
            batch_size=size,
            subject_slug=options["subject"],
            duplicates_only=options["duplicates_only"],
        )
        self.stdout.write(
            f"Run {run.id} {run.status} processed={run.processed} counts={run.counts} note={run.note}"
        )
