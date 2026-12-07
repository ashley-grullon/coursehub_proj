from django import forms  # Imports Django's built-in form system (replaces Flask's)
from django.contrib.auth.models import User  #  Imports Django's built-in User table (replaces the MySQL 'accounts' table
from django.core.validators import RegexValidator  #  Imports Django's regex validator (replaces Python's 'import re' & re.fullmatch)


class CreateUserForm(forms.ModelForm):  # Form's Django's User model (replaces Flask's manual register()
    username = forms.CharField(  # Defines username input rules 
        min_length=3,  # 
        validators=[  # List of validation rules Django runs automatically on form.is_valid()
            RegexValidator(  # Pattern checker
                regex=r'^[A-Za-z0-9]{3,20}$',  # 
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

    class Meta:  # Inner configuration class telling ModelForm which database table and columns to use
        model = User  # Connects this form to Django's built-in auth_user table 
        fields = ['username', 'email', 'password']  # The 3 columns collected during registration 

    def clean_email(self):  # runs clean_<fieldname>() when validating email
        email = self.cleaned_data.get('email').strip()  # Replaces request.form['email'].strip()
        if User.objects.filter(email=email).exists():  # Replaces SQL query: SELECT id FROM accounts WHERE email = %s
            raise forms.ValidationError('An account with that username or email already exists!')  # duplicate error message for both username and email
        return email  # Returns cleaned email back to the form

    def save(self, commit=True):  # overrides default save() so the password is hashed before saving to SQLite
        user = super().save(commit=False)  # creates the User object in memory without writing to the database yet
        user.set_password(self.cleaned_data['password'])  # generate_password_hash (method='scrypt:32768:8:3')
        if commit:  # Checks whether to write to the database immediately
            user.save()  # Replaces INSERT INTO accounts (username, password, email) VALUES (...)
        return user  # Returns the newly created User record


class LoginForm(forms.Form):  
    username = forms.CharField(max_length=20)  # Replaces request.form['username'].strip()
    password = forms.CharField(widget=forms.PasswordInput)  # Replaces request.form['password']
