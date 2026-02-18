from django.shortcuts import render
from django.http import HttpResponse
# from pages import BlogAbout

# Create your views here.

def blogHome(req):
   return HttpResponse("Blog Home Page !")

def blogAbout(req):
   # return render(req, 'MultipelApps/BlogAbout.html')
   return HttpResponse("Blog About Page !")


def blogContact(req):
   return HttpResponse("Blog Contact Page !")