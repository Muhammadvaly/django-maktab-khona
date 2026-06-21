from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index_view(request):
    return HttpResponse('<h1>This is index page</h1>')


def about_view(request):
    return HttpResponse('This is About page')

def contact_view(request):
    return HttpResponse('<h1>THis is the contact page</h1>')

