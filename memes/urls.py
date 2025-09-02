from django.urls import path 
from . import views

app_name = 'meme'

urlpatterns = [
    path('',views.index,name='index'),

    path('random/', views.get_random_meme, name='random_meme'),


]