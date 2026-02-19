from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("hello, Welcome to my first poll app")

