from django.urls import path
from . import views

app_name = 'registrasi' # Ini untuk namespace seperti kontak:index

urlpatterns = [
    path('', views.index, name='index'), # Mengarah ke URL utama app register
]