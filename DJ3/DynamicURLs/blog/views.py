from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def articleID(req, id):
    return HttpResponse(f"<h1>Content Of Article No : {id}</h1>")


def user(req, username):
    return HttpResponse(f"<h1>Username : {username}</h1>")

def article(req, year):
    return HttpResponse(f"<h1>Article OF The Year {year}</h1>")


def articleDetails(req, **kwargs):
    return HttpResponse(f"Data : {kwargs}",)
