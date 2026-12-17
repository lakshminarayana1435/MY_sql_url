from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

from app.models import *

from django.http import HttpResponse
def wish(request,name):
    return HttpResponse(f'hai {name} how r u')
