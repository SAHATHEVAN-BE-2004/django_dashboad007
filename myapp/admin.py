from django.contrib import admin

# Register your models here.

from .models import Register, Product

class RegisterAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone_number')
    search_fields = ('first_name', 'last_name', 'email', 'phone_number')
    list_filter = ('first_name', 'last_name', 'email')

admin.site.register(Register, RegisterAdmin)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'quantity', 'price')
    search_fields = ('product_name', 'quantity', 'price')

admin.site.register(Product, ProductAdmin)