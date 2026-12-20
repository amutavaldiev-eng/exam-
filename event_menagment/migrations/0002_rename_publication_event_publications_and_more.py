from django.db import migrations, models
import django.utils.timezone

class Migration(migrations.Migration):

    dependencies = [
        ('event_menagment', '0001_initial'),
    ]

    operations = [
        migrations.RenameField(
            model_name='event',
            old_name='publication',
            new_name='publications',
        ),
        migrations.AddField(
            model_name='event',
            name='created_at',
            field=models.DateTimeField(
                auto_now_add=True,
                default=django.utils.timezone.now
            ),
            preserve_default=False,
        ),
        migrations.AlterField(
            model_name='event',
            name='location',
            field=models.CharField(max_length=225),
        ),
    ]
