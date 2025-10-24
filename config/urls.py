from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import *
from accounts.views import *

urlpatterns = [
    path("admin/", admin.site.urls),
    # 로그인 뷰 (GET/POST)
    path("login", LoginView.as_view(), name="login"),
    # refresh token 발급
    path("token/refresh", TokenRefreshView.as_view(), name="token_refresh"),
]
