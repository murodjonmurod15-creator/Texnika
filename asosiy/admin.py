from django.contrib import admin

from asosiy.models import *


@admin.register(CategoryModel)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'about', 'price']

@admin.register(TexnikaModel)
class TextnikaAdmin(admin.ModelAdmin):
    list_display = ['owner', 'category', 'count', 'created', 'completed']

@admin.register(OrderModel)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['owner', 'created', 'qabul_qiluvchi']