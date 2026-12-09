from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("exams", "0006_question_audit"),
    ]

    operations = [
        migrations.AddField(
            model_name="profile",
            name="track",
            field=models.CharField(blank=True, default="", max_length=8),
        ),
    ]
