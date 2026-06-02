from django.urls import path
from . import views

app_name = 'companies'

urlpatterns = [
    path('my-company/', views.my_company, name='my_company'),
    path('edit/', views.edit_company, name='edit'),
]
