from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from app.models.url_model import Url
from app.services.create_url_service import create_short_url
from app.exceptions import InvalidCode

class UrlServiceTest(TestCase):

    def test_create_short_url(self):
        data = {'original_url': 'https://www.google.com'}
        
        url_obj = create_short_url(data)

        self.assertEqual(Url.objects.count(), 1)
        self.assertEqual(url_obj.original_url, 'https://www.google.com')

        self.assertEqual(len(url_obj.short_code), 6)
        self.assertTrue(url_obj.short_code.isalnum())
    
    def test_should_create_url_with_custom_code(self):
        data = {'original_url': 'https://www.google.com', 'custom_code': 'ASD1SC'}

        url_obj = create_short_url(data)

        self.assertEqual(Url.objects.count(), 1)
        self.assertEqual(url_obj.original_url, 'https://www.google.com')

        self.assertEqual(url_obj.short_code, 'ASD1SC')
    
    def test_should_not_create_duplicate_code(self):
        expiration = timezone.now() + timedelta(hours=1)
    
        Url.objects.create(
            original_url='https://www.google.com',
            short_code='FD231V',
            expire_at=expiration
        )

        data = {'original_url': 'https://www.google.com', 'custom_code': 'FD231V'}

        with self.assertRaises(InvalidCode):
                create_short_url(data)

