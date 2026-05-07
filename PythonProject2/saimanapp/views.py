from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def function(request):
    return render(request,'abu.html')

def function1(request):
    return render(request,'index.html')

def function2(request):
    return render(request,'abu1.htm1.html')