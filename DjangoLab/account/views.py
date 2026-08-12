from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Customer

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