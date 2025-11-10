from django.contrib import admin
from .models import Articlecategory, Article, Articlecomment


# Register your models here.
class Articleadmin(admin.ModelAdmin):
    list_display = ['title','slug','is_active','author']
    
    def save_model(self, request, obj, form, change):
        obj.author =request.user
        return super().save_model(request,obj,form,change)

class Articlecommentadmin(admin.ModelAdmin):
    list_display = ['user','create_date','parent']
admin.site.register(Articlecategory)
admin.site.register(Article,Articleadmin)
admin.site.register(Articlecomment,Articlecommentadmin)