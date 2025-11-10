from django import forms

from .models import Contactus


class Contactusforms(forms.Form):
    full_name=forms.CharField(label='نام و نام خانوادگی' ,
    error_messages={
        'required': 'لطفا نام و نام خانوادگی را وارد کنید'
    },
    widget=forms.TextInput(attrs={
        'class':'form-control',
        'placeholder':'نام و نام خانوادگی'
    })
                              )
    email=forms.EmailField(label='ایمیل' ,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'ایمیل'
        })
       )
    title=forms.CharField(label='موضوع',widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'موضوع'
    }))
    massage=forms.CharField(label='متن',widget=forms.Textarea(attrs={
        'class': 'form-control',
        'placeholder': 'متن پیام',
        'id': 'message',
        'rows': '5'
    }))

class Contactusmodelform(forms.ModelForm):

    class Meta:
        model=Contactus
        fields=['full_name','email','title','massage']
        widgets={
            'full_name':forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'نام و نام خانوادگی'
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'موضوع'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'ایمیل'
            }),
            'massage': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'متن پیام',
                'rows':'8',
                'id':'message'
            })
        }
        labels={
            'full_name':'نام و نام خانوادگی',
            'email': 'ایمیل',
            'title': 'موضوع',
            'massage': 'متن پیام'
        }