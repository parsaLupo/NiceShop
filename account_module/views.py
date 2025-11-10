from django.http import Http404
from django.shortcuts import render, redirect
from django.views import View
from .models import User
from account_module.forms import Registerform,Loginform,Forgotform,Resetform
from django.utils.crypto import get_random_string
from django.urls import reverse
from django.contrib.auth import login,logout
from utils.email_service import send_email
# Create your views here.
class Registerview(View):
    def get(self,request):
       register_form=Registerform
       context={
           'register_form':register_form
       }
       return render(request,'account_module/register_page.html',context)


    def post(self,request):
        register_form=Registerform(request.POST)
        if register_form.is_valid():
            user_email=register_form.cleaned_data.get('email')
            user: bool=User.objects.filter(email__iexact=user_email).exists()
            user_password=register_form.cleaned_data.get('password')
            if user:
                register_form.add_error('email','ایمیل تکراری می باشد')
            else:
                new_user=User(email=user_email,email_active_code=get_random_string(72),is_active=True,username=user_email)
                new_user.set_password(user_password)
                new_user.save()
                send_email('فعال سازی حساب کاربری',new_user.email,{'user':new_user},'emails/activate_account.html')
                return redirect(reverse('login-page'))
        context = {
            'register_form': register_form
        }
        return render(request, 'account_module/register_page.html', context)

class Loginview(View):
    def get(self,request):
       login_form=Loginform
       context={
           'login_form':login_form
       }
       return render(request,'account_module/login_page.html',context)


    def post(self,request):
        login_form=Loginform(request.POST)
        if login_form.is_valid():
            user_email=login_form.cleaned_data.get('email')
            user_pass = login_form.cleaned_data.get('password')
            user:User= User.objects.filter(email__iexact=user_email).first()
            if user is not None:
              if not user.is_active:
                  login_form.add_error('email','جساب کاربری شما فعال نشده است')
              else:
                  is_pass_correct = user.check_password(user_pass)
                  if is_pass_correct:
                      login(request,user)
                      return redirect(reverse('home-page'))
                  else:
                      login_form.add_error('email','نام کاربری یا کلمه عبور اشتباه است')
            else:
                login_form.add_error('email','کاربری با مشخصات وارد شده یافت نشد')

        context = {
            'login_form': login_form
        }
        return render(request, 'account_module/login_page.html', context)



class Activateaccountview(View):
    def get(self,request,email_active_code):
        user: User=User.objects.filter(email_active_code__iexact=email_active_code).first()
        if user is not None:
            if not user.is_active:
                user.is_active = True
                user.email_active_code = get_random_string(72)
                user.save()
                return redirect(reverse('login-page'))
            else:
                pass

        raise Http404
    def post(self,request):
        pass


class ForgotPasswordview(View):
    def get(self,request):
        forgot_form=Forgotform
        context={
            'forgot_form':forgot_form
        }
        return render(request,'account_module/forgot_page.html',context)

    def post(self,request):
        forgot_form=Forgotform(request.POST)
        if forgot_form.is_valid():
            user_email=forgot_form.cleaned_data.get('email')
            user:User=User.objects.filter(email__iexact=user_email)
            if user is not None:
                send_email('بازیابی کلمه عبور',user.email,{'user':user},'emails/forgot_pass.html')
                return redirect(reverse('home-page'))

        context={
            'forgot_form':forgot_form
        }
        return render(request,'account_module/forgot_page.html',context)


class ResetPasswordview(View):
    def get(self,request,email_active_code):
        user:User=User.objects.filter(email_active_code__iexact=email_active_code).first()
        if user is None:
         return redirect(reverse('login-page'))

        resetpass_form=Resetform()

        context={
           'resetpass_form':resetpass_form,
            'user':user
       }
        return render(request,'account_module/reset_page.html',context)

    def post(self,request,email_active_code):
        resetpass_form = Resetform(request.POST)
        if resetpass_form.is_valid():
            user: User = User.objects.filter(email_active_code__iexact=email_active_code).first()
            if user is None:
                return redirect(reverse('login-page'))

            user_new_pass=resetpass_form.cleaned_data.get('password')
            user.set_password(user_new_pass)
            user.email_active_code=get_random_string(72)
            user.is_active=True
            user.save()
            return redirect(reverse('login-page'))

        context = {
            'resetpass_form': resetpass_form
        }
        return render(request, 'account_module/reset_page.html', context)

class Logoutview(View):
    def get(self,request):
        logout(request)
        return redirect(reverse('login-page'))