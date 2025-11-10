from django.urls import path
from . import views

urlpatterns=[
    path('',views.Contactusview.as_view(),name='contact-page'),
]