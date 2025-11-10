from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.views.generic import TemplateView
from django.views import View
from django.urls import reverse
from account_module.models import User
from order_module.models import Order, Orderdetail
from user_panel_module.forms import Editprofilemodelform, Changepasswordform
from django.contrib.auth import logout,login
from django.utils.decorators import method_decorator

# Create your views here.
@method_decorator(login_required,name='dispatch')
class Userpaneldashboardview(TemplateView):
    template_name = 'user_panel_module/user_panel_dashboard_page.html'

@method_decorator(login_required,name='dispatch')
class Edituserprofilepageview(View):
    def get(self,request):
        current_user=User.objects.filter(id=request.user.id).first()
        edit_form=Editprofilemodelform(instance=current_user)
        context={
            'form':edit_form
        }
        return render(request,'user_panel_module/edit_profile_page.html',context)

    def post(self,request):

        current_user=User.objects.filter(id=request.user.id).first()
        edit_form = Editprofilemodelform(request.POST, request.FILES, instance=current_user)
        if edit_form.is_valid():
            edit_form.save(commit=True)

        context={
            'form': edit_form,
            'current_user':current_user
        }
        return render(request,'user_panel_module/edit_profile_page.html',context)
@method_decorator(login_required,name='dispatch')
class Chanhepasswordview(View):
    def get(self,request):
        context={
            'form':Changepasswordform()
        }
        return render(request,'user_panel_module/change_password_page.html',context)

    def post(self,request):
       form=Changepasswordform(request.POST)
       if form.is_valid():
          current_user: User=User.objects.filter(id=request.user.id).first()
          if current_user.check_password(form.cleaned_data.get('current_password')):
              current_user.set_password(form.cleaned_data.get('password'))
              current_user.save()
              logout(request)
              return redirect(reverse('login-page'))
          else:
             form.add_error('password','کلمه عبور وارد شده اشتباه می باشد')



       context = {
           'form': form,

       }
       return render(request, 'user_panel_module/change_password_page.html', context)

@login_required
def user_panel_menu_component(request):
    return render(request,'user_panel_module/components/user_panel_menu_component.html')
def user_basket(request):
    current_order, created = Order.objects.prefetch_related('orderdetail_set').get_or_create(is_paid=False, user_id=request.user.id)
    total_amount=current_order.calculate_total_amount()

    context={
        'order':current_order,
        'sum':total_amount
    }
    return render(request,'user_panel_module/user_basket.html',context)

def remove_order_detail(request):
    detail_id=request.GET.get('detail_id')
    if detail_id is None:
        return JsonResponse({
            'status':'not_found_detail_id'
        })

    # current_order, created = Order.objects.prefetch_related('orderdetail_set').get_or_create(is_paid=False, user_id=request.user.id)
    # detail=current_order.orderdetail_set.filter(id=detail_id).first()
    deletecount,deletedic= Orderdetail.objects.filter(id=detail_id,order__is_paid=False,order__user_id=request.user.id).delete()
    if deletecount==0:
        return JsonResponse({
            'status':'detail_not_found'
        })



    current_order, created = Order.objects.prefetch_related('orderdetail_set').get_or_create(is_paid=False, user_id=request.user.id)
    total_amount=current_order.calculate_total_amount()

    context={
        'order':current_order,
        'sum':total_amount
    }

    return JsonResponse({
        'status':'success',
        'body':render_to_string('user_panel_module/user_basket_content.html',context)
    })

def change_order_detail(request):
    detail_id=request.GET.get('detail_id')
    state=request.GET.get('state')
    if detail_id is None or state is None:
        return JsonResponse({
            'status':'not_found_detail_id'
        })

    order_detail=Orderdetail.objects.filter(id=detail_id,order__is_paid=False,order__user_id=request.user.id).first()
    if order_detail is None:
        return JsonResponse({
            'status':'detail not found'
        })

    if state == 'increase':
        order_detail.count +=1
        order_detail.save()
    elif state == 'decrease':
        if order_detail.count==1:
            order_detail.delete()
        else:
            order_detail.count -= 1
            order_detail.save()
    else:
        return JsonResponse({
            'status': 'state invalid'
        })


    current_order, created = Order.objects.prefetch_related('orderdetail_set').get_or_create(is_paid=False, user_id=request.user.id)
    total_amount=current_order.calculate_total_amount()

    context={
        'order':current_order,
        'sum':total_amount
    }

    return JsonResponse({
        'status':'success',
        'body':render_to_string('user_panel_module/user_basket_content.html',context)
    })