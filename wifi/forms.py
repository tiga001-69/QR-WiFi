from django import forms
from .models import WifiUser 
class WifiUserForm(forms.ModelForm):
    class Meta:
        model = WifiUser
        fields = ['line_user_id', 'first_name', 'last_name', 'phone', 'email']

        widgets = {
            'line_user_id' : forms.HiddenInput()
            'first_name' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ชื่อ'}),
            'last_name' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'นามสกุล'}),
            'phone' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'เบอร์โทร'}),
            'email' : forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'อีเมล'}),
        }