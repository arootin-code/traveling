from django.shortcuts import render

# Create your views here.

def about(request):
    return render(request, 'website/about.html')

def home(request):
    return render(request, 'website/index.html')

def elements(request):
    return render(request, 'website/elements.html')

def contact(request):
    return render(request, 'website/contact.html')




def test(request):
    return render(request , "website/test.html")

def Arootin(request):
    context = {
        "title" :  "Welcome Page" , 
        "user_name" : "Arootin" , 
        "items" : ["Apple" , "Banana" , "limon"]
    }
    
    return render(request, 'website/Arootin.html' , context)