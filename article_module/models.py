from django.db import models
from account_module.models import User
# Create your models here.
class Articlecategory(models.Model):
    parent=models.ForeignKey('Articlecategory',null=True,blank=True,on_delete=models.CASCADE,verbose_name='parent category')
    title=models.CharField(max_length=200,verbose_name='title')
    url_title=models.CharField(max_length=200,unique=True,verbose_name='title link')
    is_active=models.BooleanField(default=True,verbose_name='active or not')

    def __str__(self):
        return self.title



class Article(models.Model):
    title=models.CharField(max_length=200,verbose_name='title')
    slug=models.SlugField(max_length=200,db_index=True,allow_unicode=True,verbose_name='title in url')
    image=models.ImageField(upload_to='images/articles',verbose_name='image')
    is_active=models.BooleanField(default=True,verbose_name='active or not')
    short_text=models.TextField(verbose_name='short text')
    text=models.TextField(verbose_name='main text')
    selected_category=models.ManyToManyField(Articlecategory,verbose_name='category')
    author=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='writer',null=True)
    creat_date=models.DateTimeField(auto_now_add=True,verbose_name='date')

    def get_jalali_creat_time(self):
        return self.creat_date.strftime('%H:%M')
    def __str__(self):
        return self.title

class Articlecomment(models.Model):
    article=models.ForeignKey(Article,on_delete=models.CASCADE,verbose_name='article')
    parent=models.ForeignKey('Articlecomment',null=True,blank=True,on_delete=models.CASCADE,verbose_name='parent')
    user=models.ForeignKey(User,on_delete=models.CASCADE,verbose_name='user')
    create_date=models.DateTimeField(auto_now_add=True,verbose_name='date')
    text=models.TextField(verbose_name='comment')

    def __str__(self):
        return str(self.user)
    def get_jalali_creat_time(self):
        return self.create_date.strftime('%H:%M')
