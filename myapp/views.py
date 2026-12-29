from django.shortcuts import render,redirect, get_object_or_404
from . models import ProductAddingModel,Register
from . forms import RegisterForm, UpdateForm
from django.core.mail import send_mail
from django.conf import settings
 
def home(request):
    product = ProductAddingModel.objects.all()
    return render(request, "home.html",{"product":product})

def about(request):
    return render(request, "about.html") 
def service(request):
    return render(request, "service.html")
def contact(request):
    return render(request, "contact.html")
def product(request):
    if request.method == "POST":
        product_image = request.FILES.get("image")
        product_name = request.POST.get("name")
        price = request.POST.get("price")
        quantity = request.POST.get("quantity")
        description = request.POST.get("description")

        data = ProductAddingModel(
         image = product_image,
         name =  product_name,
         price = price,
         quantity = quantity,
         description = description
        )
        data.save()
        print("Saved")
    return render(request, "product.html")

def update_product(request, pk):
    form = ProductAddingModel.objects.get(id=pk)
    return render(request, "update_product.html", {"form":form})

def delete_product(request, pk):
    data = ProductAddingModel.objects.get(id=pk)
    if request.method == "POST":
        data.delete()
        return redirect("home")
    return render(request,'delete_product.html')
    

def register(request):
    form = RegisterForm(request.POST, request.FILES)
    if request.method =="POST":
        if form.is_valid():
            user = form.save()
            subject = "Registration Successful"
            message = f"""
                       Hello { user.full_name },
                       your registration success 

                       Thank you 
                       """
            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL,[user.email], fail_silently=False)
            print("data saved")
    else:
        form = RegisterForm()
    return render(request, "register.html",{"form":form})


def update(request, pk):
    form = get_object_or_404(Register, id =pk)
    if request.method == "POST":
        user = UpdateForm(request.POST, instance=user)
        if form. is_valid():
            form.save()
            print("DATA SAVED")
            return redirect("home")
        else:
            form = UpdateForm(instance=user)
    return render (request,"update.html", {"form":form})  
 


def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = Register.objects.filter(full_name=username, password=password).first()
        if user:
            request.session["user_id"]=user.id
            request.session["name"]=user.full_name
            request.session["email"]=user.email
            response = redirect("dashboard") 
            response.set_cookie("user_name", user.full_name, max_age=60)
            return response
    return render(request, "login.html")


def dashboard(request):
    return render(request, "dashboard.html") 


def profile(request):
    users = request.session.get("user_id")
    user = Register.objects.get(id=users)
    return render(request, "profile.html",{"key":user})

from .models import UserRegister
from .serializers import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response 
from rest_framework import status   

class UserList(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def get(self, request):
        users = UserRegister.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

class UserDetails(APIView):
    def get(self, request,pk):
        user = UserRegister.objects.get(id=pk)
        serializer = UserSerializer(user)
        return Response(serializer.data)
        