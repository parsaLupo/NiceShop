from django.contrib import admin
from . import models
# Register your models here.
class Productadmin(admin.ModelAdmin):
    list_filter = ['category','is_active',]
    list_display = ['title','price','is_active','short_description']
admin.site.register(models.Product,Productadmin)
admin.site.register(models.Productcategory)
admin.site.register(models.Productag)
admin.site.register(models.Productbrand)
admin.site.register(models.Productvisit)
admin.site.register(models.Productgallery)