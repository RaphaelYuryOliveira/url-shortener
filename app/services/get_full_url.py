from django.db import models
from app.models.url_model import Url
from django.utils import timezone
from app.exceptions import UrlNotFound, UrlExpired
import pdb;

def get_url_by_code(short_code: str) -> str:
    url_entry = Url.objects.filter(short_code=short_code).first()

    if not url_entry:
        raise UrlNotFound(f"Code not found: {short_code}")

    if url_entry.expire_at < timezone.now():
        raise UrlExpired(f"Code expired: {short_code}")

    
    return url_entry.original_url
