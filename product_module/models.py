from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify
from account_module.models import User



class Productcategory(models.Model):
  title = models.CharField(max_length=300,verbose_name='subject',db_index=True)
  url_title=models.CharField(max_length=300,verbose_name='url subject',db_index=True)
  is_active=models.BooleanField(verbose_name='active or not')
  def __str__(self):
    return self.title

class Productbrand(models.Model):
  title = models.CharField(max_length=300,verbose_name='subject',db_index=True)
  url_title=models.CharField(max_length=300,verbose_name='url name',db_index=True,default='som')
  is_active=models.BooleanField(verbose_name='active or not')

  def __str__(self):
    return self.title



class Product(models.Model):
  title = models.CharField(max_length=300)
  price = models.IntegerField(verbose_name='cost')
  brand=models.ForeignKey(Productbrand,on_delete=models.CASCADE,null=True,blank=True)
  image=models.ImageField(upload_to='images/products',null=True,blank=True,verbose_name='photo')
  category= models.ManyToManyField(Productcategory,null=True,related_name='product_categories')
  short_description = models.CharField(max_length=360,null=True,verbose_name='short des',db_index=True)
  description = models.TextField(verbose_name='description',db_index=True)
  is_active = models.BooleanField(default=False,verbose_name='active or not')
  slug = models.SlugField(default='',null=False,db_index=True,unique=True)
  is_delete = models.BooleanField(verbose_name='delete or not')

  def save( self,*args,**kwargs):
    self.slug=slugify(self.title)
    super().save(*args,**kwargs)

  def get_absolute_url(self):
    return reverse('product_detail',args=[self.slug])


  def __str__(self):
    return f"{self.title} ({self.price})"
class Productag(models.Model):
  caption=models.CharField(max_length=200,null=True,blank=True,db_index=True)
  product = models.ForeignKey(Product,on_delete=models.CASCADE)
  def __str__(self):
    return self.caption


class Productvisit(models.Model):
  product=models.ForeignKey('Product',on_delete=models.CASCADE,verbose_name='product')
  ip=models.CharField(max_length=30,verbose_name='user ip')
  user=models.ForeignKey(User,null=True,blank=True,verbose_name='user',on_delete=models.CASCADE)
  def __str__(self):
    return self.product.title

class Productgallery(models.Model):
  product=models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='product')
  image=models.ImageField(upload_to='images/product_gallery',verbose_name='image')

  def __str__(self):
    return self.product.title