from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = ("username", "email", "nickname", "default_mode", "sort", "is_staff")
    list_filter = ("default_mode", "sort", "is_staff", "is_superuser", "is_active")

    fieldsets = UserAdmin.fieldsets + (
        (
            "SafeMemo Settings",
            {
                "fields": (
                    "nickname",
                    "time_limit",
                    "use_biometrics",
                    "security_warnings",
                    "default_mode",
                    "sort",
                )
            },
        ),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("nickname", "default_mode", "sort")}),
    )
