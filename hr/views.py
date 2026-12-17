from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.mail import send_mail
from django.db import transaction
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from openpyxl import Workbook

from .forms import RegisterForm, LoginForm
from .models import Kingdom, King, KingdomTest, TestAttempt, Enrollment, ActionLog


def write_log(user, action, details=""):
    ActionLog.objects.create(user=user, action=action, details=details)


def home(request):
    register_form = RegisterForm()
    login_form = LoginForm(request, data=request.POST if request.method == "POST" else None)
    if request.method == "POST":
        if "register" in request.POST:
            register_form = RegisterForm(request.POST)
            if register_form.is_valid():
                user = register_form.save(commit=False)
                user.set_password(register_form.cleaned_data["password"])
                user.save()
                write_log(user, "Регистрация", "Создан новый пользователь")
                if user.role == "king":
                    King.objects.create(user=user, kingdom=user.kingdom)
                messages.success(request, "Регистрация прошла успешно. Теперь войдите.")
                return redirect("home")
        elif "login" in request.POST and login_form.is_valid():
            user = login_form.get_user()
            login(request, user)
            write_log(user, "Авторизация", "Пользователь вошёл в систему")
            return redirect("dashboard")
    return render(request, "home.html", {
        "register_form": register_form, "login_form": login_form,
        "kingdoms": Kingdom.objects.all()
    })


@login_required
def dashboard(request):
    user = request.user
    if user.role == "king":
        king_profile = get_object_or_404(King, user=user)
        candidates = []
        test = KingdomTest.objects.filter(kingdom=king_profile.kingdom).first()
        if test:
            attempts = TestAttempt.objects.filter(test=test).select_related("candidate")
            for attempt in attempts:
                if not Enrollment.objects.filter(subject=attempt.candidate).exists():
                    candidates.append(attempt)
        return render(request, "king_dashboard.html", {
            "candidates": candidates, "kingdom": king_profile.kingdom,
            "count": Enrollment.objects.filter(king=user).count()
        })
    enrollment = Enrollment.objects.filter(subject=user).select_related("king").first()
    test = KingdomTest.objects.filter(kingdom=user.kingdom).first()
    attempt = TestAttempt.objects.filter(candidate=user, test=test).first() if test else None
    return render(request, "subject_dashboard.html", {
        "enrollment": enrollment, "test": test, "attempt": attempt
    })


@login_required
def take_test(request, test_id):
    test = get_object_or_404(KingdomTest, id=test_id, kingdom=request.user.kingdom)
    if request.user.role != "subject":
        return redirect("dashboard")
    if TestAttempt.objects.filter(candidate=request.user, test=test).exists():
        messages.info(request, "Вы уже проходили это испытание.")
        return redirect("dashboard")
    if request.method == "POST":
        answers = {}
        for i, question in enumerate(test.questions):
            answers[str(i)] = request.POST.get(f"q_{i}") == "true"
        passed = all(answers.get(str(i)) == bool(q.get("answer")) for i, q in enumerate(test.questions))
        TestAttempt.objects.create(candidate=request.user, test=test, answers=answers, passed=passed)
        write_log(request.user, "Прохождение испытания", f"{test.code}; результат: {passed}")
        messages.success(request, "Ответы сохранены.")
        return redirect("dashboard")
    return render(request, "take_test.html", {"test": test})


@login_required
@transaction.atomic
def enroll_subject(request, attempt_id):
    if request.user.role != "king":
        return redirect("dashboard")
    attempt = get_object_or_404(TestAttempt, id=attempt_id)
    king = get_object_or_404(King, user=request.user)
    if attempt.test.kingdom != king.kingdom or not attempt.passed:
        messages.error(request, "Кандидат не подходит по результатам испытания.")
        return redirect("dashboard")
    if Enrollment.objects.filter(subject=attempt.candidate).exists():
        messages.error(request, "Кандидат уже зачислен.")
        return redirect("dashboard")
    if Enrollment.objects.filter(king=request.user).count() >= 3:
        messages.error(request, "У короля уже максимальное количество подданных (3).")
        return redirect("dashboard")
    Enrollment.objects.create(subject=attempt.candidate, king=request.user)
    write_log(request.user, "Зачисление подданного", f"Зачислен: {attempt.candidate.username}")
    if attempt.candidate.pigeon_email:
        send_mail(
            "Вы зачислены!",
            f"Король {request.user.username} принял вас в подданные королевства {king.kingdom}.",
            None, [attempt.candidate.pigeon_email], fail_silently=True
        )
    messages.success(request, "Подданный зачислен. Уведомление отправлено (в учебной версии — в консоль).")
    return redirect("dashboard")


@login_required
def logout_view(request):
    logout(request)
    return redirect("home")


@user_passes_test(lambda u: u.is_superuser)
def export_logs(request):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Логи"
    sheet.append(["Дата", "Пользователь", "Действие", "Детали"])
    for item in ActionLog.objects.select_related("user").all():
        sheet.append([item.created_at.strftime("%Y-%m-%d %H:%M"), item.user.username if item.user else "", item.action, item.details])
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="action_logs.xlsx"'
    workbook.save(response)
    return response
