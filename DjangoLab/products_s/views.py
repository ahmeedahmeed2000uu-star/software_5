from django.shortcuts import render
from .models import Product, Category

def menu_view(request):
    # جلب جميع المنتجات والأقسام من قاعدة البيانات
    products = Product.objects.all()
    categories = Category.objects.all()
    
    # وضعها في حقيبة (context) لنرسلها للصفحة
    context = {
        'products': products,
        'categories': categories,
    }
    
    # عرضها في صفحة HTML سنقوم بتصميمها الآن
    return render(request, 'products_s/menu.html', context)