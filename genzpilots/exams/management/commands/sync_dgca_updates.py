from django.core.management.base import BaseCommand

from exams.dgca_sync import sync_dgca_updates


class Command(BaseCommand):
    help = "Fetch official DGCA Pariksha pilot notices and the 2026 exam calendar."

    def handle(self, *args, **options):
        result = sync_dgca_updates(force=True)
        self.stdout.write(
            "DGCA sync complete. Notices stored: "
            f"{result.get('notices', 0)}. New or changed: {result.get('new', 0)}."
        )
