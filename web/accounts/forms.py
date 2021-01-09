from django import forms
from django.forms import ModelForm

from accounts.models import MyUser


class MyUserForm(forms.Form):
        first_name = forms.CharField(widget=forms.TextInput(attrs={'required': True,'class': 'form-control b-r-xl'}))
        last_name = forms.CharField(widget=forms.TextInput(attrs={'required': True, 'class': 'form-control b-r-xl'}))
        email = forms.EmailField(widget=forms.TextInput(attrs={'class': 'form-control b-r-xl', 'type':'email'}))
        cel = forms.IntegerField(widget=forms.NumberInput(attrs={'class': 'form-control b-r-xl'}))
        password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','type':'password'}))
        confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'type': 'password'}))
        deseo_ofertas = forms.BooleanField(widget=forms.CheckboxInput(attrs={'class':"custom-control-input",'type':'checkbox'}))
