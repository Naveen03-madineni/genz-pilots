from django.apps import AppConfig


class ExamsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "exams"

    def ready(self):
        from exams.dgca_worker import start_dgca_worker

        start_dgca_worker()
