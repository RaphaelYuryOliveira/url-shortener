from django.test import TestCase
from app.models.url_model import Url
from app.services.create_url_service import create_short_url

class UrlServiceTest(TestCase):

    def test_create_short_url(self):
        data = {'original_url': 'https://www.google.com'}
        
        url_obj = create_short_url(data)

        self.assertEqual(Url.objects.count(), 1)
        self.assertEqual(url_obj.original_url, 'https://www.google.com')

        self.assertEqual(len(url_obj.short_code), 6)
        self.assertTrue(url_obj.short_code.isalnum())