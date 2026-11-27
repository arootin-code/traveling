from django.shortcuts import render , redirect
from .forms import inputform
from .models import Mails_contact,Posts
from .serializers import PostSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status


# Create your views here.

# def form_works(request):
#     if request.method == 'POST':
#         name = request.POST.get('name')
#         email = request.POST.get('email')
#         subject = request.POST.get('subject')
#         message = request.POST.get('message')
        
#         Mails_contact.objects.create(name=name , email=email , subject=subject , message=message)
#         return redirect('website/contact.html')

#     return render(request , 'website/contact.html')


def about(request):
    return render(request, 'website/about.html')

def home(request):
    return render(request, 'website/index.html')

def elements(request):
    return render(request, 'website/elements.html')

def contact(request):
    if request.method == 'POST':
        form = inputform(request.POST)
        if form.is_valid():
            form.save()
    
    form = inputform()
    
    return render(request, 'website/contact.html' , {'form' : form})




def test(request):
    return render(request , "website/test.html")

def Arootin(request):
    context = {
        "title" :  "Welcome Page" , 
        "user_name" : "Arootin" , 
        "items" : ["Apple" , "Banana" , "limon"]
    }
    
    return render(request, 'website/Arootin.html' , context)

@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE'])
def post_list(request):
    return Response({'massagge' : 'Ok API is working ..............'})

@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE'])
def post_new(request):
    post = Posts.objects.all()
    serializer = PostSerializer(post , many=True)
    return Response(serializer.data)


@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE'])
def post_detail(request,id):
    try:
        post = Posts.objects.get(pk=id)
        serializer = PostSerializer(post)
        return Response(serializer.data)
    except:
        return Response({"detail": "Post not found"},status=status.HTTP_404_NOT_FOUND)