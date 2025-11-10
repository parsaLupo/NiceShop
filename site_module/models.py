from django.db import models

# Create your models here.
class Siteseetting(models.Model):
    site_name=models.CharField(max_length=200,verbose_name='site name')
    site_url=models.CharField(max_length=200,verbose_name='site url')
    address=models.CharField(max_length=200,verbose_name='address')
    phone=models.CharField(max_length=200,null=True,blank=True,verbose_name='phone')
    fax=models.CharField(max_length=200,null=True,blank=True,verbose_name='fax')
    email=models.CharField(max_length=200,null=True,blank=True,verbose_name='email')
    copy_right=models.TextField(verbose_name='text of copy right')
    about_us_text=models.TextField(verbose_name='about-us text')
    site_logo=models.ImageField(upload_to='images/site_setting/',verbose_name='site logo')
    is_main_setting=models.BooleanField(verbose_name='main setting')

    def __str__(self):
        return self.site_name


class Footerlinkbox(models.Model):
    title=models.CharField(max_length=200,verbose_name='title')

    def __str__(self):
        return self.title


class Footerlink(models.Model):
    title = models.CharField(max_length=200, verbose_name='title')
    url = models.URLField(max_length=200, verbose_name='url')
    footer_link_box=models.ForeignKey(Footerlinkbox,on_delete=models.CASCADE,verbose_name='category')
    def __str__(self):
        return self.title


class Slider(models.Model):
    title=models.CharField(max_length=200,verbose_name='title')
    url=models.URLField(max_length=200,verbose_name='link')
    url_title=models.CharField(max_length=200,verbose_name='link title')
    text=models.TextField(verbose_name='text')
    image=models.ImageField(upload_to='images/slider',verbose_name='image',null=True)
    is_active=models.BooleanField(verbose_name='active or not',default=True)

    def __str__(self):
        return self.title


class Sitebanner(models.Model):
    class Sitebannerpositions(models.TextChoices):
        product_list='product_list','product_list'
        product_detail='product_detail','product_detail'
        about_us='about_us','about_us'
    title=models.CharField(max_length=300,verbose_name='title')
    url=models.URLField(max_length=400,null=True,blank=True,verbose_name='url')
    image=models.ImageField(upload_to='images/banners',verbose_name='image')
    is_active=models.BooleanField(verbose_name='active or not')
    position=models.CharField(max_length=300,choices=Sitebannerpositions.choices,verbose_name='position')

    def __str__(self):
        return self.title