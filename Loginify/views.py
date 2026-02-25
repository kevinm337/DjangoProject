from django.shortcuts import render, redirect
from .models import UserDetails
from django.db import IntegrityError
from django.http import HttpResponse


def signup(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        try:
            UserDetails.objects.create(
                username=username,
                email=email,
                password=password
            )
            return redirect("login")  # after signup go to login
        except IntegrityError:
            return render(request, "Loginify/signup.html", {"error": "Email already exists."})

    return render(request, "Loginify/signup.html")

def hello(request):
    return HttpResponse("Hello, world!")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        user = UserDetails.objects.filter(email=email, password=password).first()
        if not user:
            return render(request, "Loginify/login.html", {"error": "Invalid email or password."})

        return render(request, "Loginify/success.html", {"username": user.username})

    return render(request, "Loginify/login.html")