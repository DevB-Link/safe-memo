from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.core.validators import validate_email
from django.core.exceptions import ValidationError

User = get_user_model()


class CustonBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        user = None

        if username:
            try:
                validate_email(username)
                user = User.objects.filter(email__iexact=username).first()

            except ValidationError:
                user = User.objects.filter(username=username).first()

        if not user:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user

        return None
