from django.shortcuts import render
from django.http import HttpResponse
from .data import e
from .models import Emp,Student
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib import auth
def users(request):
    if request.method=='POST':
        name=request.POST['uname']
        email=request.POST['email']
        pwd=request.POST['pwd']
        if User.objects.filter(username=name).exists():
            messages.info(request,'username already exist')
            return render(request,'user.html')
        elif User.objects.filter(email=email).exists():
            messages.info(request,'email already exist')
            return render(request,'user.html')
        if len(pwd)<8:
            messages.info(request,'password is too short')
            return render(request,'user.html')
        else:
            user=User.objects.create_user(username=name,email=email,password=pwd)
            user.save()
            messages.info(request,'signedup sucessfully')
            return render(request,'user.html')
    else:
        return render(request,'user.html')
def home(request):
    if request.method=='POST':
        e=Emp()
        e.name=request.POST['name']
        s=request.POST['sal']
        e.sal=int(s)
        e.save()
        data=Emp.objects.all()
        return render(request,'show.html',{'data':data})
    else:
        data=Emp.objects.all()
        return render(request,'show.html',{'data':data})
        #return render(request,'page.html')
def addname(request):
    uname=request.POST['uname']
    return render(request,'home.html',{'uname':uname})
def deleteemp(request):
    eid=request.GET['eid']
    Emp.objects.get(id=eid).delete()
    data=Emp.objects.all()
    return render(request,'show.html',{'data':data})
def updateemp(request):
    e=Emp()
    eid=request.POST['eid']
    e.id=int(eid)
    e.name=request.POST['name']
    sal=request.POST['sal']
    e.sal=int(sal)
    e.save()
    data=Emp.objects.all()
    return render(request,'show.html',{'data':data})
def searchemp(request):
    e=Emp()
    eid=request.POST['eid']
    try:
        data=Emp.objects.get(id=eid)
        return render(request,'show.html',{'data':[data]})
    except:
        messages.info(request,'user not found')
        return render(request,'show.html',{'data':[]})
def ulogin(request):
    if request.method=='POST':
        name=request.POST['uname']
        pwd=request.POST['pwd']
        user=auth.authenticate(username=name,password=pwd)
        print(name,pwd,user)
        if user is not None:
            auth.login(request,user)
            return render(request,'uhome.html')
        else:
            messages.info(request,'Invalid username and password')
            return render(request,'ulogin.html')   
    else:
        return render(request,'ulogin.html')
def ulogout(request):
    auth.logout(request)
    messages.info(request,'loggedout sucessfully')
    return render(request,'ulogin.html')