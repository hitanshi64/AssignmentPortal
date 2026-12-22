from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.contact_home_view, name='index'),
]
