from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

# Create your views here.
from django.http import HttpResponse
from .models import Destination

def index(request):
    # dest1=Destination()
    # dest1.name="Mumbai"
    # dest1.desc="the city of india's rivers food and culture"
    # dest1.price=800
    # dest1.img="https://www.thewowstyle.com/wp-content/uploads/2015/01/nature-images..jpg"
    # dest2=Destination()
    # dest2.name="London"
    # dest2.desc="the city of the queen"
    # dest2.price=1000
    # dest2.img="https://www.thewowstyle.com/wp-content/uploads/2015/01/nature-images..jpg"

    # dest3=Destination()
    # dest3.name="New York"
    # dest3.desc="the city of happiness for girls and playboys"
    # dest3.price= 3455
    # dest3.img="https://www.thewowstyle.com/wp-content/uploads/2015/01/nature-images..jpg"

    # dest4=Destination()
    # dest4.name="shivam"
    # dest4.desc="he is a good boy"
    # dest4.price=45
    # dest4.img=""

    # dest5=Destination()
    # dest5.name="rahul"
    # dest5.desc="he is a fucking badass"
    # dest5.price=5
    # dest5.img=""

    # dests1=[dest5,dest4]

    # return render(request, 'index.html',{"dest1":dest1,"dest2":dest2,"dest3":dest3,"dests1":dests1})

    dests=Destination.objects.all()
    return render(request, 'index.html',{"dests":dests})

def fuckRahul(request):
    return render(request, 'about.html')

def fuckRahulBySuraj(request):
    return render(request, 'contact.html')

def news(request):
    return render(request, 'news.html')

def successful(request):
    return render(request, 'successful.html')

def login(request):
    return render(request, 'login.html')

# def register(request):
#     return render(request, 'from.html')

def register(request):
    if request.method == 'POST':
        first_name =request.POST['first_name']
        last_name =request.POST['last_name']
        username =request.POST['username']
        email =request.POST['email']
        password =request.POST['password1']
        confirm_password=request.POST['password2']
        if password!=confirm_password:
            messages.error(request, 'password do not match')
            return redirect('contact')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'email already exists')
            return redirect('contact')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'username already exists')
            return redirect('contact')
        else:
            User.objects.create_user(username=username,first_name=first_name,last_name=last_name,email=email,password=password)
            messages.success(request,"registration successful!!!")
            print("hurray!!!")
            return redirect('success')
    else:
        return render(request, 'from.html')


def login(request):
    if request.method == 'POST':
        username =request.POST['username']
        password =request.POST['password']
        user = User.objects.filter(username=username).first()
        if user is None:
            messages.error(request, 'username does not exist')
            return redirect('login')
        else:
            if user.check_password(password):
                return redirect('index')
            else:
                messages.error(request, 'password is incorrect')
                return redirect('login')
            