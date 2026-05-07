from django.shortcuts import render, redirect

from newapp.form import StudentForm, Collageform
from newapp.models import Student, Collage


# Create your views here.
def function(request):
    form = StudentForm()
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return  redirect('index')
    return render(request,'index.html',{'form':form})



def new(request):
    data = Student.objects.all()
    return render(request,'new.html',{'data':data})



def show(request):
    form = Collageform()
    if request.method == 'POST':
        form = Collageform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    return render(request,'index1.html',{'form':form})

def show2(request):
    data = Collage.objects.all()
    return render(request,'new2.html',{'data':data})



def std_edit(request,id):
    data = Student.objects.get(id=id)
    form = StudentForm(instance=data)
    if request.method == 'POST':
        form = StudentForm(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('new')

    return render(request,'edit.html',{'data':data,'form':form})


def std_delete(request,id):
    data = Student.objects.get(id=id)
    data.delete()
    return redirect('new')


def clg_edit(request,id):
    data = Collage.objects.get(id=id)
    form = Collageform(instance=data)
    if request.method == 'POST':
        form = Collageform(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('new2')

    return render(request,'edit.html',{'data':data,'form':form})

def clg_delete(request,id):
    data = Collage.objects.get(id=id)
    data.delete()
    return redirect('new2')

