from django.http import HttpResponse
from django.shortcuts import render

def home (request):
    # return HttpResponse("This is a Home page")
    return render(request,"home.html")

def about (request):
    return HttpResponse ("This is a our about page")

def contact(request):
    return HttpResponse ("this is a contact page")

def all_chai(request):
    return render(request,"chai/all_chai.html")