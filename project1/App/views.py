from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def App(request):
    return HttpResponse('Swiggy App')
