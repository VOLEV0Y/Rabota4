from django import forms
from .models import User, Request


class RegisterForm(forms.ModelForm):
    password = forms.CharField(label='Пароль', min_length=8, widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'password', 'full_name', 'birth_date', 'phone', 'email']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'phone': forms.TextInput(attrs={
                'maxlength': "18",
                'data-mask': "8 (000) 000-00-00", 
                'placeholder': "8 (___) ___-__-__",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone'].initial = '8('

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        user.save()
        return user


class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['transport', 'start_date', 'payment']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }
