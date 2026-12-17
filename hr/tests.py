from django.test import TestCase, Client
from django.urls import reverse
from .models import Kingdom, User, King, KingdomTest, TestAttempt, Enrollment

class KingdomHrTests(TestCase):
    def setUp(self):
        self.kingdom = Kingdom.objects.create(name="Тестовое королевство")
        self.king = User.objects.create_user(username="king", password="pass12345", role="king", kingdom=self.kingdom)
        King.objects.create(user=self.king, kingdom=self.kingdom)
        self.subject = User.objects.create_user(username="subject", password="pass12345", role="subject", kingdom=self.kingdom, age=20)
        self.test = KingdomTest.objects.create(
            kingdom=self.kingdom, code="TEST-1",
            questions=[{"text": "Верно?", "answer": True}]
        )

    def test_kingdom_page(self):
        response = self.client.get("/api/kingdoms/")
        self.assertEqual(response.status_code, 200)

    def test_candidate_can_submit_test(self):
        self.client.login(username="subject", password="pass12345")
        response = self.client.post(f"/test/{self.test.id}/", {"q_0": "true"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(TestAttempt.objects.filter(candidate=self.subject).exists())

    def test_king_can_enroll_successful_candidate(self):
        attempt = TestAttempt.objects.create(candidate=self.subject, test=self.test, answers={"0": True}, passed=True)
        self.client.login(username="king", password="pass12345")
        response = self.client.post(f"/enroll/{attempt.id}/")
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Enrollment.objects.filter(subject=self.subject, king=self.king).exists())
