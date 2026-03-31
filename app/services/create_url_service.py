import secrets
import string
from django.db import models
from app.models.url_model import Url
from django.utils import timezone
from datetime import timedelta
from app.exceptions import InvalidCode

def create_short_url(data: dict) -> Url:
    if data.get('custom_code'):

        if Url.objects.filter(short_code=data.get('custom_code')).exists():
            raise InvalidCode('Invalid Code')

        short_code = data.get('custom_code')
    else:
        short_code = generate_short_code()

    expiration = timezone.now() + timedelta(hours=1)
    
    new_url = Url.objects.create(
        original_url=data['original_url'],
        short_code=short_code,
        expire_at=expiration
    )

    return new_url


def generate_short_code() -> str:
    characters = string.ascii_letters + string.digits

    while True:
        code = ''.join(secrets.choice(characters) for _ in range(6))

        if not Url.objects.filter(short_code=code).exists():
            return code