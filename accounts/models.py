from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator


class User(AbstractUser):
    class Mode(models.TextChoices):
        NORMAL = "NORMAL", "일반"
        SENSITIVE = "SENSITIVE", "민감"

    class Sort(models.TextChoices):
        NEW_CREATE = "NEW_CREATE", "최신작성순"
        NEW_EDIT = "NEW_EDIT", "최신수정순"
        OLD_CREATE = "OLD_CREATE", "과거작성순"
        OLD_EDIT = "OLD_EDIT", "과거수정순"
        TITLE = "TITLE", "제목순"

    nickname = models.CharField(
        max_length=30, blank=True, default="", help_text="프로필 표시용 별명"
    )
    time_limit = models.IntegerField(
        default=2,
        validators=[MinValueValidator(0)],
        help_text="민감 메모 조회 가능 시간(분)",
    )
    use_biometrics = models.BooleanField(default=False, help_text="생체인식 사용 여부")
    security_warnings = models.BooleanField(
        default=False, help_text="일반 모드에서 민감 정보 알림 받을지 여부"
    )
    default_mode = models.CharField(
        max_length=10,
        choices=Mode.choices,
        default=Mode.NORMAL,
        help_text="메모 작성 시 기본 모드(민감/일반)",
    )
    sort = models.CharField(
        max_length=15,
        choices=Sort.choices,
        default=Sort.NEW_CREATE,
        help_text="정렬 순서",
    )

    # username, email 등은 AbstractUser에 그대로 있음 (로그인은 username)
    def __str__(self):
        return self.username or self.email or f"User#{self.pk}"
