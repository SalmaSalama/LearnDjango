from django.contrib import admin
from django.urls import path
from .views import test, article

urlpatterns = [
    path('', test, name="blog_index"),
    path('article_<int:numero>/' ,article),
    #path('article2/' ,article_2),
    #path('article3/' ,article_3)
]