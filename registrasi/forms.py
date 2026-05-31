from django import forms

class RegistrasiForm(forms.Form):
    nama = forms.CharField()
    email = forms.EmailField()
    no_hp = forms.CharField()
    prodi = forms.CharField()
    alamat = forms.CharField()