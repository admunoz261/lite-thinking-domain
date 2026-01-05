from django.contrib import admin
from .models import Company, Product, Inventory, Person

# Register your models here.
admin.site.register(Company)
admin.site.register(Product)
admin.site.register(Inventory)
admin.site.register(Person)
