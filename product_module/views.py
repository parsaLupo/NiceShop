from django.shortcuts import render, get_object_or_404
from django.views.generic.base import TemplateView
from django.views.generic import ListView,DeleteView
from utils.convertors import group_list
from site_module.models import Sitebanner
from utils.http_service import get_client_ip
from .models import Product, Productcategory, Productbrand, Productvisit, Productgallery
from django.db.models import Avg, Count


class Product_listview(ListView):
    template_name = 'product_module/product_lists.html'
    model = Product
    context_object_name = 'products'
    ordering = ['price']
    paginate_by = 4
    
    def get_context_data(self, *, object_list=None, **kwargs):
        context=super(Product_listview,self).get_context_data()
        context['banners']=Sitebanner.objects.filter(is_active=True,position__exact=Sitebanner.Sitebannerpositions.product_list)
        return context

    def get_queryset(self):
        base_query=super(Product_listview,self).get_queryset()
        category_name=self.kwargs.get('cat')
        brand_name=self.kwargs.get('brand')
        if category_name is not None:
            base_query=base_query.filter(category__url_title__iexact=category_name)

        if brand_name is not None:
            base_query=base_query.filter(brand__url_title__iexact=brand_name)
        return base_query

# def product_detail(request,slug):
#     product =get_object_or_404(Product , slug=slug)
#     return render(request,'product_module/product_detail.html',{
#         'product': product
#     })

class Product_detailview(DeleteView):
    template_name = 'product_module/product_detail.html'
    model = Product

    def get_context_data(self, *, object_list=None, **kwargs):
        loaded_product=self.object
        context=super(Product_detailview,self).get_context_data()
        context['banners']=Sitebanner.objects.filter(is_active=True,position__exact=Sitebanner.Sitebannerpositions.product_detail)
        galleries=list(Productgallery.objects.filter(product_id=loaded_product.id).all())
        galleries.insert(0,loaded_product)
        context['product_galleries']=group_list(galleries,3)
        context['related_product']=group_list(list(Product.objects.filter(brand_id=loaded_product.brand_id).exclude(pk=loaded_product.id).all()[:12]),3)
        user_ip=get_client_ip(self.request)
        user_id=None
        if self.request.user.is_authenticated:
            user_id=self.request.user.id

        has_been_visited=Productvisit.objects.filter(ip__iexact=user_id,product_id=loaded_product.id).exists()
        if not has_been_visited:
            new_visit=Productvisit(ip=user_ip,user_id=user_id,product_id=loaded_product.id)
            new_visit.save()



        return context

def product_categories_component(request):
    product_categories=Productcategory.objects.filter(is_active=True)
    context={
        'categories':product_categories
    }
    return render(request,'product_module/components/product_categories_component.html',context)

def product_brands_component(request):
    product_brands=Productbrand.objects.annotate(products_count=Count('product')).filter(is_active=True)
    context={
        'brands':product_brands
    }
    return render(request,'product_module/components/product_brands_component.html',context)