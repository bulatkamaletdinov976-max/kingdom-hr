from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("test/<int:test_id>/", views.take_test, name="take_test"),
    path("enroll/<int:attempt_id>/", views.enroll_subject, name="enroll_subject"),
    path("logout/", views.logout_view, name="logout"),
    path("logs/export/", views.export_logs, name="export_logs"),
]
