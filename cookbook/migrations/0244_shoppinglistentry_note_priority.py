from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cookbook', '0243_auto_20261018_1149'),
    ]

    operations = [
        migrations.AddField(
            model_name='shoppinglistentry',
            name='note',
            field=models.CharField(blank=True, default='', max_length=256),
        ),
        migrations.AddField(
            model_name='shoppinglistentry',
            name='priority',
            field=models.CharField(choices=[('OPTIONAL', 'Optional'), ('NORMAL', 'Normal'), ('URGENT', 'Urgent')], default='NORMAL', max_length=16),
        ),
    ]
