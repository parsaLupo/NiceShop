from django.urls import path
from . import views

urlpatterns =[
    path('',views.Index_pageview.as_view(),name='home-page'),
    path('about-us',views.Aboutview.as_view(),name='about-page')



]