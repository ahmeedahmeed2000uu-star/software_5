from django import forms
from .models import Product

# الطريقة الأولى: فورم تقليدي (غير مرتبط بقاعدة بيانات مباشرة - مثل البحث)
class SearchForm(forms.Form):
    query_text = forms.CharField(label='ابحث عن صنف', max_length=100)

# الطريقة الثانية: ModelForm (مرتبط بقاعدة البيانات بشكل مباشر لإنشاء المنتجات)
class ProductModelForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price']

# الطريقة الثالثة: فورم مخصص بحقول تفصيلية إضافية
class ContactForm(forms.Form):
    sender_name = forms.CharField(label='اسم الزبون', max_length=50)
    message = forms.CharField(label='رأي أو ملاحظة', widget=forms.Textarea)