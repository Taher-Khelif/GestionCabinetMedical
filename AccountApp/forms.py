from django import forms

from .models import Doctor

class DoctorForm(forms.ModelForm):
    class Meta:
        model : Doctor
        fields = ['license_number', 'phone', 'specialities']
        windgets = {
            'license_number': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'specialities': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }