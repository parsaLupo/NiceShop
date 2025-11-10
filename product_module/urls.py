from django.urls import path
from . import views

urlpatterns =[
    path('',views.Product_listview.as_view(),name='product_list'),
    path('cat/<cat>',views.Product_listview.as_view(),name='product_categories_list'),
    path('brands/<brand>', views.Product_listview.as_view(), name='product_brands_list'),
    path('<slug:slug>',views.Product_detailview.as_view(),name='product_detail')
]