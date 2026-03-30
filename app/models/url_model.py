from django.db import models

class Url(models.Model):
    original_url = models.CharField(max_length=2000)
    short_code = models.CharField(max_length=15, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expire_at = models.DateTimeField()
