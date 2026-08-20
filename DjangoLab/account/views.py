from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.shortcuts import render
from django.db.models import Sum, Count, Avg, F
# from .models import Customer, Product
from .models import Customer
from products_s.models import Product

@csrf_exempt
def api_login_customer(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        account = data.get('account')
        code = data.get('code')
        phone = data.get('phone')

        if not account or not code or not phone:
            return JsonResponse({'status': 'error', 'message': 'جميع الحقول إلزامية'})

        customer, created = Customer.objects.get_or_create(
            account=account,
            defaults={'code': code, 'phone': phone, 'points': 0}
        )
        if not created:
            customer.code = code
            customer.phone = phone
            customer.save()

        return JsonResponse({
            'status': 'success', 
            'account': customer.account, 
            'points': customer.points
        })
    return JsonResponse({'status': 'error', 'message': 'Invalid method'})

def api_get_customers(request):
    customers = list(Customer.objects.values('account', 'phone', 'points'))
    return JsonResponse({'customers': customers})

# دالة الدوال السبع الخاصة بالمنتجات المطلوبة من الدكتورة
def cafe_dashboard_view(request):
    # 1. دالة all() لجلب كافة المنتجات
    all_products = Product.objects.all()

    # 2. دالة filter() لتصفية المنتجات التي سعرها أكبر من 500
    expensive_items = Product.objects.filter(price__gt=500)

    # 3. دالة exclude() لاستثناء قسم المشروبات
    non_drinks = Product.objects.exclude(category='drinks')

    # 4. دالة get() لجلب منتج محدد بالرقم المعرف
    try:
        special_item = Product.objects.get(id=1)
    except Product.DoesNotExist:
        special_item = None

    # 5. دالة order_by() لترتيب المنتجات تنازلياً بحسب السعر
    sorted_products = Product.objects.order_by('-price')

    # 6. دالة count() لحساب العدد الإجمالي للأصناف
    total_count = Product.objects.count()

    # 7. دالة aggregate() لحساب إجمالي مجموع أسعار الأصناف
    total_sum = Product.objects.aggregate(Sum('price'))

    context = {
        'all_products': all_products,
        'expensive_items': expensive_items,
        'non_drinks': non_drinks,
        'special_item': special_item,
        'sorted_products': sorted_products,
        'total_count': total_count,
        'total_sum': total_sum,
    }
    return render(request, 'students/home.html', context)


def menu_view(request):
    # جلب جميع المنتجات لعرضها في صفحة القائمة
    products = Product.objects.all()
    
    context = {
        'products': products,
    }
    return render(request, 'menu.html', context)