from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("exams", "0009_hub_features"),
    ]

    operations = [
        migrations.AddField(
            model_name="officialupdate",
            name="source_key",
            field=models.CharField(blank=True, max_length=80, null=True, unique=True),
        ),
    ]
