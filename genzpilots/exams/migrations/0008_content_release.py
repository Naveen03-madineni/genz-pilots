from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("exams", "0007_profile_track"),
    ]

    operations = [
        migrations.CreateModel(
            name="ContentRelease",
            fields=[
                ("key", models.CharField(max_length=40, primary_key=True, serialize=False)),
                ("revision", models.CharField(max_length=80)),
            ],
        ),
    ]
