from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('', views.payment_home_view, name='index'),
]
