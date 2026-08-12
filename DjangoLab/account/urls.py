from django.urls import path
from . import views

urlpatterns = [
    path('api/login-customer/', views.api_login_customer, name='api_login_customer'),
    path('api/get-customers/', views.api_get_customers, name='api_get_customers'),
]