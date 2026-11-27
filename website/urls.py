from django.urls import path
from website.views import Arootin, contact, elements,test,about,home,post_list,post_new,post_detail

app_name = "website"

urlpatterns = [
    path("test/" , test , name="test"),
    path("Arootin/" , Arootin , name="Arootin"),
    path('about/' , about , name='about'),
    path('home/' , home , name='home'),
    path('elements/' , elements , name='elements'),
    path('contact/' , contact , name='contact'),
    path('post_list/' , post_list , name='post_list'),
    path('post_new/' , post_new , name='post_new'),
    path('post_detail/<int:id>/' , post_detail , name='post_detail'),

]
