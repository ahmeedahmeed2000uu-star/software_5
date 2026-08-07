from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('products_s.urls')),  # لكي تفتح واجهة المنتجات مباشرة في الصفحة الرئيسية
    path('account/', include('account.urls')),
    path('products_s/', include('products_s.urls')),
]