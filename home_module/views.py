from django.db.models import Count
from django.shortcuts import render
from django.views import View
from django.views.generic import TemplateView

from product_module.models import Product, Productcategory
from site_module.models import Siteseetting, Footerlinkbox, Slider
from utils.convertors import group_list

# Create your views here.



class Index_pageview(TemplateView):
    template_name = 'home_module/index_page.html'

    def get_context_data(self, **kwargs):
        context=super(Index_pageview,self).get_context_data(**kwargs)
        slider=Slider.objects.filter(is_active=True)
        context['slider']=slider
        latest_product=Product.objects.filter(is_active=True,is_delete=False).order_by('-id')
        most_visit_product=Product.objects.filter(is_active=True,is_delete=False).annotate(visit_count=Count('productvisit')).order_by('-visit_count')[:12]
        context['latest_product']=group_list(latest_product)
        context['most_visit_product']=group_list(most_visit_product)
        categories=list(Productcategory.objects.filter(is_active=True)[:6])
        categories_products=[]
        for category in categories:
            item={
                'id':category.id,
                'title':category.title,
                'products':list(category.product_categories.all())
            }
            categories_products.append(item)

        context['categories_product']=categories_products
        return context


def site_header_component(request):
    setting: Siteseetting =Siteseetting.objects.filter(is_main_setting=True).first()
    context={
        'site_setting':setting
    }
    return render(request,'shared/site_header_component.html',context)

def site_footer_component(request):
    setting: Siteseetting =Siteseetting.objects.filter(is_main_setting=True).first()
    footer_link_boxes = Footerlinkbox.objects.all()
    for item in footer_link_boxes:
        item.footerlink_set
    context={
        'site_setting':setting,
        'footer_link_boxes':footer_link_boxes
    }
    return render(request,'shared/site_footer_component.html',context)


class Aboutview(TemplateView):
    template_name = 'home_module/about_page.html'

    def get_context_data(self, **kwargs):
       context=super(Aboutview,self).get_context_data(**kwargs)
       site_setting=Siteseetting.objects.filter(is_main_setting=True).first()

       context['site_setting']=site_setting
       return context