from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm

from .models import UserProfile

User = get_user_model()


class UserRegistrationForm(forms.ModelForm):
    """
    Register a new buyer account.
    """

    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(),
    )

    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(),
    )

    class Meta:
        model = User

        fields = [
            "username",
            "email",
        ]

    def clean_email(self):

        email = self.cleaned_data["email"].lower()

        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "Email already exists."
            )

        return email

    def clean(self):

        cleaned_data = super().clean()

        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2:

            if password1 != password2:

                raise forms.ValidationError(
                    "Passwords do not match."
                )

        return cleaned_data

    def save(self, commit=True):

        user = super().save(commit=False)

        user.email = self.cleaned_data["email"].lower()

        user.set_password(
            self.cleaned_data["password1"]
        )

        if commit:
            user.save()

        return user



class UserLoginForm(AuthenticationForm):
    """
    Authenticate users using email.
    """

    username = forms.EmailField(
        label="Email",
    )


class UserProfileForm(forms.ModelForm):
    """
    Update user profile.
    """

    class Meta:

        model = UserProfile

        fields = [
            "display_name",
            "phone",
            "address_summary",
        ]


class SellerApprovalRequestForm(forms.ModelForm):
    """
    Submit seller approval request.
    """

    class Meta:

        model = UserProfile

        fields = [
            "phone",
            "address_summary",
        ]

    def clean_phone(self):

        phone = self.cleaned_data["phone"]

        if len(phone) < 10:

            raise forms.ValidationError(
                "Enter a valid phone number."
            )

        return phone

    def save(self, commit=True):

        profile = super().save(commit=False)

        profile.seller_status = (
            UserProfile.SellerStatus.PENDING
        )

        if commit:
            profile.save()

        return profile



