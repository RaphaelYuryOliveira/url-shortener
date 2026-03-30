from django.test import TestCase
from django.utils import timezone
from app.services.get_full_url import get_url_by_code
from app.models.url_model import Url
from freezegun import freeze_time
from datetime import datetime
from app.exceptions import UrlExpired, UrlNotFound

class GetUrlServiceTest(TestCase):

    def setUp(self):
        expire_at = datetime(2026, 3, 30, 13, 0, 0)
        Url.objects.create(original_url="http://test.com", short_code="d15wkk", expire_at=timezone.make_aware(expire_at))
   
    @freeze_time("2026-03-30 12:00:00")
    def test_should_get_url(self):
        url = get_url_by_code("d15wkk")

        self.assertEqual(url, "http://test.com")

    @freeze_time("2026-03-30 14:00:00")
    def test_should_not_find_expired_url(self):
        with self.assertRaises(UrlExpired):
            get_url_by_code("d15wkk")

    def test_should_not_find_url(self):
        with self.assertRaises(UrlNotFound):
            get_url_by_code("d25wkk")


        