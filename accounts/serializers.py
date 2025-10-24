from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class LoginSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["id"] = user.id
        token["username"] = user.username
        return token

    def validate(self, attrs):
        data = super().validate(attrs)

        # 유저 정보 리턴
        data["user"] = {
            "id": self.user.id,
            "username": self.user.username,
            "nickname": self.user.nickname,
            "email": self.user.email,
            "time_limit": self.user.time_limit,
            "use_biometrics": self.user.use_biometrics,
            "security_warnings": self.user.security_warnings,
            "default_mode": self.user.default_mode,
            "sort": self.user.sort,
        }
        return data
