from django.contrib import admin
from .models import Siteseetting, Footerlinkbox, Footerlink, Slider, Sitebanner

# Register your models here.
admin.site.register(Siteseetting)
admin.site.register(Footerlinkbox)
admin.site.register(Footerlink)
admin.site.register(Slider)
admin.site.register(Sitebanner)