from django.shortcuts import render
from .models import Practice

# Create your views here.

def home(request):
    return render(request,'home.html')


def home1(request,pk):
    data2=Practice.objects.get(id=pk)
    userdata={'id':data2.id,
                "name":data2.name,
                "email":data2.email,
                "contact":data2.contact}
    return render(request,'home.html',{'userdata':userdata})

def about(request,pk):
    data2=Practice.objects.get(id=pk)
    userdata={
                'id':data2.id,
                "name":data2.name,
                "email":data2.email,
                "contact":data2.contact

            }
    return render(request,'about.html',{'userdata':userdata})

def registration(request):
    if request.method=="POST":
        n=request.POST.get('name')
        e=request.POST.get('email')
        c=request.POST.get('contact')
        p=request.POST.get('password')
        cp=request.POST.get('cpassword')

        print(n,e,c,p,cp)

        data=Practice.objects.filter(email=e)
        if data:
            msg1='email is already exits'
            return render(request,'registration.html',{'msg1':msg1})
        
        else:
            if p==cp:
                Practice.objects.create(name=n,email=e,contact=c,password=p)
                msg2='registration done'
                return render(request,'login.html',{'msg2':msg2})
            else:
                msg3='password and confirm password not match'
                return render(request,'registration.html',{'msg3':msg3})

    return render(request,'registration.html')

def login(request):
    if request.method=="POST":
        email1=request.POST.get('email')
        psw1=request.POST.get('password')

        data1=Practice.objects.filter(email=email1)
        if data1:
            data2=Practice.objects.get(email=email1)
            psw2=data2.password
            
        
        if psw1==psw2:
            msg4='login succesfully'
            userdata={
                'id':data2.id,
                "name":data2.name,
                "email":data2.email,
                "contact":data2.contact

            }
            return render(request,'dashboard.html',{'msg':msg4,'userdata':userdata})
        else:
            msg5='password does not match'
            return render(request,'login.html')
        
    else:
        msg6='email not registred'
        return render(request,'login.html')    
        
        
    
    return render(request,'login.html')


def dashboard(request,pk):
    data2=Practice.objects.get(id=pk)
    userdata={
                'id':data2.id,
                "name":data2.name,
                "email":data2.email,
                "contact":data2.contact

            }
    return render(request,'dashboard.html',{'userdata':userdata})


def showall(request,pk):
    all=Practice.objects.all()
    data2=Practice.objects.get(id=pk)
    userdata={
                'id':data2.id,
                "name":data2.name,
                "email":data2.email,
                "contact":data2.contact

            }
    return render(request,'showall.html',{'userdata':userdata,'all':all})    
    
