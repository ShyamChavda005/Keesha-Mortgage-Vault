from django.db import models
from django.db.models.functions import Now
from django.utils import timezone


class services(models.Model):
    tag = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=500)
    created_at = models.DateTimeField(default=timezone.now, db_default=Now())

    class Meta:
        db_table = 'services'
