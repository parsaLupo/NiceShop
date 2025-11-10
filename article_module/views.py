from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.views.generic import DetailView
from django.views.generic.list import ListView
from jalali_date import datetime2jalali,date2jalali

from article_module.models import Article, Articlecategory, Articlecomment


# Create your views here.
class Articlelistview(ListView):
    model = Article
    paginate_by = 5
    template_name = 'article_module/article_page.html'
    def get_context_data(self, *args, **kwargs):
         context=super(Articlelistview,self).get_context_data(*args,**kwargs)

         return context

    def get_queryset(self):
        query=super(Articlelistview,self).get_queryset()
        category_name=self.kwargs.get('category')
        if category_name is not None:
            query=query.filter(selected_category__url_title__iexact=category_name)
        return query


def article_category_components(request):

    article_main_categories=Articlecategory.objects.prefetch_related('articlecategory_set').filter(is_active=True,parent_id=None)
    context={
        'main_categories':article_main_categories
    }
    return render(request,'article_module/components/article_categories_components.html',context)


class Articledetailview(DetailView):
    model = Article
    template_name = 'article_module/article_detail_page.html'
    print('its not from here')

    def get_queryset(self):
        query=super(Articledetailview,self).get_queryset()
        query=query.filter(is_active=True)
        return query

    def get_context_data(self, **kwargs):
        context=super(Articledetailview,self).get_context_data()
        article: Article=kwargs.get('object')

        context['comments']=Articlecomment.objects.filter(article_id=article.id,parent=None).order_by('-create_date').prefetch_related('articlecomment_set')
        context['comments_count'] = Articlecomment.objects.filter(article_id=article.id).count()
        return context

def add_article_comment(request):
    if request.user.is_authenticated:
        article_id=request.GET.get('article_id')
        article_comment=request.GET.get('article_comment')
        parent_id=request.GET.get('parent_id')
        new_comment=Articlecomment(article_id=article_id,text=article_comment,user_id=request.user.id,parent_id=parent_id)
        new_comment.save()
        context={
            'comments':Articlecomment.objects.filter(article_id=article_id,parent=None).order_by('-create_date').prefetch_related('articlecomment_set'),
            'comments_count':Articlecomment.objects.filter(article_id=article_id).count()
        }
        return render(request,'article_module/includes/article_comments_partial.html',context)
    return HttpResponse('hello')