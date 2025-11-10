from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):

    avatar = models.ImageField(upload_to='images/profile', verbose_name='avatar',null=True,blank=True)
    email_active_code=models.CharField(max_length=300,verbose_name='activation code')
    about_user=models.TextField(blank=True,verbose_name='about user',null=True)
    address=models.TextField(null=True,blank=True,verbose_name='address')
    def __str__(self):
        if self.first_name is not '' and self.last_name is not '':
           return self.get_full_name()

        return self.email