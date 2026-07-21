from django.urls import path
from website.views import Arootin, contact, elements,test,about,home

app_name = "website"

urlpatterns = [
    path("test/" , test , name="test"),
    path("Arootin/" , Arootin , name="Arootin"),
    path('about/' , about , name='about'),
    path('home/' , home , name='home'),
    path('elements/' , elements , name='elements'),
    path('contact/' , contact , name='contact'),

]
