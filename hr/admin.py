from django.contrib import admin
from .models import Kingdom, KingdomTest, User, King, TestAttempt, Enrollment, ActionLog

@admin.register(Kingdom)
class KingdomAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(KingdomTest)
class KingdomTestAdmin(admin.ModelAdmin):
    list_display = ("kingdom", "code")
    search_fields = ("code", "kingdom__name")

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "role", "kingdom", "age", "pigeon_email")
    list_filter = ("role", "kingdom")

admin.site.register(King)
admin.site.register(TestAttempt)
admin.site.register(Enrollment)

@admin.register(ActionLog)
class ActionLogAdmin(admin.ModelAdmin):
    list_display = ("created_at", "user", "action")
    list_filter = ("action",)
    readonly_fields = ("created_at",)
