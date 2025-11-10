from django.db import models

# Create your models here.
class Contactus(models.Model):
    title= models.CharField(max_length=300,verbose_name='subject')
    email=models.EmailField(max_length=300,verbose_name='email')
    full_name=models.CharField(max_length=300,verbose_name='full name')
    massage=models.TextField(verbose_name='massage')
    created_date=models.DateTimeField(verbose_name='date ',auto_now_add=True)
    responce = models.TextField(verbose_name='reply of admin ', null=True,blank=True)
    is_read_by_admin = models.BooleanField(verbose_name='read or not',default=False)
    def __str__(self):
        return self.title
