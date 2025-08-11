from django.forms import ModelForm
from django_recaptcha.fields import ReCaptchaField
from django_recaptcha.widgets import ReCaptchaV2Checkbox

from Project.models import *


class CommentForm(ModelForm):
    captcha = ReCaptchaField(
        widget=ReCaptchaV2Checkbox(
            attrs={"data-theme": "dark", "data-callback": "captchaCallback"}
        )
    )  # specify dark theme + js callback func

    class Meta:
        model = PostComment
        fields = ["name", "content"]
