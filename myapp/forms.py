from django import forms
from .models import Register
import re


class RegisterForm(forms.ModelForm):
    class Meta:
        model = Register
        fields = "__all__"

    def clean_full_name(self):
        full_name = self.cleaned_data["full_name"]
        if len(full_name) <4:
            raise forms.ValidationError("full_name must contain minmum 4 characters")
        return full_name
    def clean_email(self):
        email = self.cleaned_data["email"]
        if Register.objects.filter(email=email).exists():
            raise forms.ValidationError("email already exists")
        return email
    def clean_password(self):
        password = self.cleaned_data["password"]
        if len(password) <8:
            raise forms.ValidationError("password must contain 8 char")
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError("password must be atleast one uppercase")
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError("password must be atleast one lowercase")
        if not re.search(r'[0-9]',password):
            raise forms.ValidationError("password must contain atleast one number")
        if not re.search(r'[!@#$%^&*(),<>.;:_]', password):
            raise forms.ValidationError("password must atleast one special char")
        
        return password


class UpdateForm(forms.ModelForm):
    class Meta:
        model = Register
        fields = ("__all__")