from django.shortcuts import render
from django.http import HttpResponse

# from pages import BlogAbout

# Create your views here.

def shopHome(req):
   return HttpResponse("Shop Home Page !")

def shopAbout(req):
   # return render(req, 'MultipelApps/BlogAbout.html')
   return HttpResponse("Shop About Page !")


def shopContact(req):
   return HttpResponse("Shop Contact Page !")