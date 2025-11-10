from django.urls import path
from . import views
urlpatterns=[
    path('register/',views.Registerview.as_view(),name='register-page'),
    path('login',views.Loginview.as_view(),name='login-page'),
    path('logout',views.Logoutview.as_view(),name='logout-page'),
    path('forgot_pass',views.ForgotPasswordview.as_view(),name='forgot-page'),
    path('reset_pass/<email_active_code>',views.ResetPasswordview.as_view(),name='reset-page'),
    path('activate-code/<email_active_code>',views.Activateaccountview.as_view(),name='activate-account')
]