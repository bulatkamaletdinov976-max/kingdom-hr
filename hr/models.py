from django.db import models
from django.contrib.auth.models import AbstractUser


class Kingdom(models.Model):
    name = models.CharField("Наименование", max_length=100, unique=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    ROLE_CHOICES = [("king", "Король"), ("subject", "Подданный")]
    role = models.CharField("Роль", max_length=10, choices=ROLE_CHOICES)
    kingdom = models.ForeignKey(Kingdom, on_delete=models.PROTECT, related_name="users", null=True, blank=True)
    age = models.PositiveIntegerField("Возраст", null=True, blank=True)
    pigeon_email = models.EmailField("Голубь (email)", blank=True)

    def __str__(self):
        return self.username


class King(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="king_profile")
    kingdom = models.ForeignKey(Kingdom, on_delete=models.PROTECT, related_name="kings")

    def __str__(self):
        return f"{self.user.username} ({self.kingdom})"


class KingdomTest(models.Model):
    kingdom = models.OneToOneField(Kingdom, on_delete=models.CASCADE, related_name="entrance_test")
    code = models.CharField("Уникальный код", max_length=30, unique=True)
    questions = models.JSONField("Вопросы и правильные ответы", default=list)

    def __str__(self):
        return f"Испытание {self.kingdom}"


class TestAttempt(models.Model):
    candidate = models.ForeignKey(User, on_delete=models.CASCADE, related_name="attempts")
    test = models.ForeignKey(KingdomTest, on_delete=models.CASCADE, related_name="attempts")
    answers = models.JSONField(default=dict)
    passed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("candidate", "test")

    def __str__(self):
        return f"{self.candidate} — {self.test}"


class Enrollment(models.Model):
    subject = models.OneToOneField(User, on_delete=models.CASCADE, related_name="enrollment")
    king = models.ForeignKey(User, on_delete=models.PROTECT, related_name="subjects")
    enrolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject} принят королём {self.king}"


class ActionLog(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=100)
    details = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.created_at}: {self.action}"
