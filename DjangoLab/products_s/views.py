# from django.shortcuts import render
# from .models import Product, Category

# def menu_view(request):
#     # جلب جميع المنتجات والأقسام من قاعدة البيانات
#     products = Product.objects.all()
#     categories = Category.objects.all()
    
#     # وضعها في حقيبة (context) لنرسلها للصفحة
#     context = {
#         'products': products,
#         'categories': categories,
#     }
    
#     # عرضها في صفحة HTML سنقوم بتصميمها الآن
#     return render(request, 'products_s/menu.html', context)
# from django.shortcuts import render, redirect
# from .forms import ProductModelForm, SearchForm, ContactForm

# # دالة لإضافة منتج جديد باستخدام الـ ModelForm المرتبط بقاعدة البيانات
# def add_product_view(request):
#     if request.method == 'POST':
#         form = ProductModelForm(request.POST)
#         if form.is_valid():
#             form.save() # يقوم بحفظ المنتج الجديد في قاعدة البيانات مباشرة
#             return redirect('menu_view') # بعد الحفظ، يوجه المستخدم إلى صفحة القائمة
#     else:
#         form = ProductModelForm()
    
#     return render(request, 'add_product.html', {'form': form})

# # دالة لتجربة فورم البحث (الفورم التقليدي)
# def search_product_view(request):
#     form = SearchForm(request.GET or None)
#     results = []
#     if form.is_valid():
#         query = form.cleaned_data.get('query_text')
#         results = Product.objects.filter(name__icontains=query) # بحث بالاسم باستخدام QuerySet
        
#     return render(request, 'search.html', {'form': form, 'results': results})
from django.shortcuts import render, redirect
from .models import Product, Category
from .forms import ProductModelForm, SearchForm, ContactForm

def menu_view(request):
    # جلب جميع المنتجات والأقسام من قاعدة البيانات
    products = Product.objects.all()
    categories = Category.objects.all()
    
    # وضعها في حقيبة (context) لنرسلها للصفحة
    context = {
        'products': products,
        'categories': categories,
    }
    
    # عرضها في صفحة HTML
    return render(request, 'products_s/menu.html', context)


# دالة لإضافة منتج جديد باستخدام الـ ModelForm المرتبط بقاعدة البيانات
def add_product_view(request):
    if request.method == 'POST':
        form = ProductModelForm(request.POST)
        if form.is_valid():
            form.save() # يقوم بحفظ المنتج الجديد في قاعدة البيانات مباشرة
            return redirect('menu_view') # بعد الحفظ، يوجه المستخدم إلى صفحة القائمة
    else:
        form = ProductModelForm()
    
    return render(request, 'products_s/add_product.html', {'form': form})


# دالة لتجربة فورم البحث (الفورم التقليدي)
def search_product_view(request):
    form = SearchForm(request.GET or None)
    results = []
    if form.is_valid():
        query = form.cleaned_data.get('query_text')
        results = Product.objects.filter(name__icontains=query) # بحث بالاسم باستخدام QuerySet
        
    return render(request, 'products_s/search.html', {'form': form, 'results': results})

from django.shortcuts import render
from .models import Product

def cafe_dashboard_view(request):
    # جلب جميع المنتجات أو تطبيق الدوال السبعة لعرضها في الداشبورد
    products = Product.objects.all()
    context = {
        'products': products,
    }
    return render(request, 'products_s/menu.html', context) # أو أي صفحة عرض لديكِ