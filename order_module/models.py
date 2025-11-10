from django.db import models
from account_module.models import User
from product_module.models import Product
# Create your models here.
class Order(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='user')
    is_paid=models.BooleanField(verbose_name='paid or not')
    payment_date=models.DateField(verbose_name='payment date',null=True,blank=True)


    def calculate_total_amount(self):
        total_amount = 0
        if self.is_paid:

            for order_detail in self.orderdetail_set.all():
                total_amount += order_detail.final_price * order_detail.count

        else:
            for order_detail in self.orderdetail_set.all():
                total_amount += order_detail.product.price * order_detail.count

        return total_amount




    def __str__(self):
        return str(self.user)


class Orderdetail(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,verbose_name='order')
    product=models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='product')
    final_price=models.IntegerField(null=True,blank=True,verbose_name='final price of self product')
    count=models.IntegerField(verbose_name='count')

    def get_total_price(self):
        return self.count * self.product.price

    def __str__(self):
        return str(self.order)



