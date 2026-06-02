from django.test import TestCase
from django.urls import reverse
from .models import Newsletter, Recipient


class NewsletterModelTest(TestCase):
    def test_create_newsletter(self):
        newsletter = Newsletter.objects.create(file="test.pdf")
        self.assertIsNotNone(newsletter.id)

    def test_recipient_creation(self):
        recipient = Recipient.objects.create(email="test@example.com")
        self.assertEqual(recipient.email, "test@example.com")
        self.assertTrue(recipient.is_subscribed)

    def test_recipient_unique_email(self):
        Recipient.objects.create(email="test@example.com")
        with self.assertRaises(Exception):
            Recipient.objects.create(email="test@example.com")


class RecipientAPITest(TestCase):
    def test_get_recipients_empty(self):
        response = self.client.get("/api/recipients")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"recipients": []})

    def test_add_recipient(self):
        response = self.client.post(
            "/api/recipients/add",
            {"email": "new@example.com"},
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Recipient.objects.count(), 1)

    def test_get_recipients_with_data(self):
        Recipient.objects.create(email="one@example.com")
        Recipient.objects.create(email="two@example.com")
        response = self.client.get("/api/recipients")
        self.assertEqual(len(response.json()["recipients"]), 2)
