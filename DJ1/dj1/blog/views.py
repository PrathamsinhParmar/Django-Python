from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse("Welcome To The Home Page Of E-Commerse Application")

def about(request):
    return HttpResponse("Welcome To The About Page")

def contact(request):
    return HttpResponse("Welcome To Contact Page")
