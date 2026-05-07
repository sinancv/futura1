from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def function1(request):
    return render(request, 'index.html')

def functions(request):
    return render(request, 'index1.html')


