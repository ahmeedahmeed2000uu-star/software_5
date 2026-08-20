from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

class Employee(models.Model):
    name = models.CharField(max_length=100)
    # باقي الحقول...

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    # 1. علاقة واحد إلى واحد (One-to-One): ربط جدول الموظف بملف صلاحيات خاص به
class EmployeeProfile(models.Model):
    employee = models.OneToOneField(Employee, on_delete=models.CASCADE)
    shift_hours = models.CharField(max_length=50, default='صباحية')
    badge_code = models.CharField(max_length=20)

    def __str__(self):
        return f"صلاحيات الموظف: {self.employee.name}"


# 2. جدول الطلبات لربطه بالمنتجات
class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    # علاقة كثير إلى كثير (Many-to-Many): الطلب الواحد يمكن أن يحتوي على عدة منتجات، والمنتج يظهر في عدة طلبات
    products = models.ManyToManyField(Product)

    def __str__(self):
        return f"طلب رقم {self.id} - {self.customer_name}"