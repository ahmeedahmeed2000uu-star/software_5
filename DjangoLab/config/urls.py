from django.contrib import admin
from django.views.generic.base import RedirectView
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(url='/products_s/menu/')), # إعادة توجيه فورية للمنيو
    path('account/', include('account.urls')),
    path('products_s/', include('products_s.urls')),
]
