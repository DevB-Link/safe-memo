from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import *
from accounts.serializers import LoginSerializer


class LoginView(TokenObtainPairView):
    # 로그인 화면
    def get(self, request):
        return Response({"message": "로그인 페이지"})

    # 로그인 인증 + Access, Refresh 토큰 발급
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.validated_data, status=200)
