from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.menu_view, name='menu'),
    
        # مسار إضافة منتج جديد (عبر الـ ModelForm)
        path('add-product/', views.add_product_view, name='add_product'),
        
        # مسار البحث (عبر الفورم التقليدي)
        path('search/', views.search_product_view, name='search_product'),
        
        # مسار لوحة الـ Dashboard التي تحتوي على الدوال السبع للـ QuerySet
        path('dashboard/', views.cafe_dashboard_view, name='cafe_dashboard'),
]