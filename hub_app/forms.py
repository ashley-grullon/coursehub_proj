from django import forms
from django.contrib.auth.models import User
from django.core.validators import RegexValidator


class CreateUserForm(forms.ModelForm):
    username = forms.CharField(
        min_length=3,
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z0-9]{3,20}$',
                message='Username must be 3 to 20 letters and numbers!'
            )
        ]
    )
    email = forms.EmailField(max_length=100, required=True)
    password = forms.CharField(
        min_length=8,
        max_length=128,
        widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean_email(self):
        email = self.cleaned_data.get('email').strip()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with that username or email already exists!')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    username = forms.CharField(max_length=20)
    password = forms.CharField(widget=forms.PasswordInput)

