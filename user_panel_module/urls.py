from django.urls import path
from . import views
urlpatterns=[
    path('',views.Userpaneldashboardview.as_view(),name='user-panel-dashboard'),
    path('change-pass', views.Chanhepasswordview.as_view(), name='change-password -page'),
    path('edit-profile',views.Edituserprofilepageview.as_view(),name='edit-profile-page'),
    path('user-basket', views.user_basket, name='user-basket-page'),
    path('remove-order-detail', views.remove_order_detail, name='remove-order-detail'),
    path('change-order-detail', views.change_order_detail, name='change-order-detail'),
]