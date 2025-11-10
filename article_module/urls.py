from django.urls import path

from article_module import views

urlpatterns=[
     path('',views.Articlelistview.as_view(),name='article-page'),
     path('add-article-comment',views.add_article_comment,name='add-article-comment'),
     path('cat/<str:category>',views.Articlelistview.as_view(),name='article-by_category'),
     path('<pk>',views.Articledetailview.as_view(),name='article-dateil_page'),

]