from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()


class RegisterForm(forms.ModelForm):

      password = forms.CharField(
        widget=forms.PasswordInput()
    )
      class Meta:
        model = User

        fields = [
            "username",
            "email",
            "password",
            "phone_number",
            "date_of_birth",
            "profile_picture",
        ]

class updateProfileForm(forms.ModelForm):
    class Meta:
        model=User 
        fields=[
            "email",
            "phone_number",
            "date_of_birth",
            "profile_picture",
        ]