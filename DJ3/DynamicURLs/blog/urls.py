from http.client import HTTPResponse
from urllib import request

from django.urls import path, re_path
from . import views
from DJ3.DynamicURLs.blog.urls import orderDetails

urlpatterns = [
    path('article/<int:id>/', views.articleID, name="articleID"),
    path('user/<str:username>/', views.user, name="user"),

    path('articledetails/<int:year>/<int:month>/<int:day>/', views.articleDetails, name="articleDetails"),  # Using **kwargs  -> Multiple Arguments without writing manual multiple paths


    # re_path -> Rejex -> used for patten matching in urls like year, day

    re_path(r'^article/year/(?P<year>[0-9]{4})/$', views.article, name="article"),
    
    # re_path(r'^article/(?P<year>[0-9]{4}/(?P<month>[0-9]{2}))/$', views.articleDetails, name="articleDetails"),
    


    # Question Answers Of The Topic : URL Parameter

    # # path
    # path('add/<int:num1>/<int:num2>/', views.calculatorAdd, name="calculatorAdd"),

    # # view.py
    # def calculatorAdd(request, **kwargs):
    #     return HttpResponse(f"Result = {kwargs['num1'] + kwargs['num2']}")


    # # view.py
    # def greeting(request, username):
    #     return HttpResponse(f"Hello {username}, Welcome to Django!")

    # # path
    # path('hello/<str:username>/', view.greeting, name="greeting")
        

    # # views.py
    # def orderDetails(request, productId, productName):
    #     return HttpResponse(f"Order Id: {productId} <br> Product Name: {productName}")

    # # path
    # path('order/<int:productid>/<str:productname>/', views.orderDetails, name="orderDetails")



    # # view
    # def result(request, marks):
    #     if(marks > 100):
    #         return HttpResponse(f"Please enter valid marks!")
    #     elif(marks >= 40):
    #         return HttpResponse(f"Pass")
    #     else:
    #         return HttpResponse(f"Fail")

    # # path
    # path('marks/<int:marks>/', views.result, name="result")


]           
