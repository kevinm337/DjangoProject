from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError
from .models import UserDetails
import json


# ------------------------
# Task 2: Hello World
# ------------------------
def hello(request):
    return HttpResponse("Hello, world!")


# ------------------------
# Task 3: Signup + Login (Templates)
# ------------------------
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
            return render(request, "Loginify/confirm.html") 
        except IntegrityError:
            return render(request, "Loginify/signup.html", {"error": "Email already exists."})

    return render(request, "Loginify/signup.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")

        user = UserDetails.objects.filter(email=email, password=password).first()
        if not user:
            return render(request, "Loginify/login.html", {"error": "Invalid email or password."})

        return render(request, "Loginify/success.html", {"username": user.username})

    return render(request, "Loginify/login.html")


# ------------------------
# Task 5: CRUD APIs (Postman)
# ------------------------
def get_all_users(request):
    if request.method != "GET":
        return JsonResponse({"error": "GET required"}, status=405)

    users = list(UserDetails.objects.values("username", "email"))
    return JsonResponse({"users": users})


def get_user_by_email(request, email):
    if request.method != "GET":
        return JsonResponse({"error": "GET required"}, status=405)

    user = UserDetails.objects.filter(email=email.lower()).values("username", "email").first()
    if not user:
        return JsonResponse({"error": "User not found"}, status=404)

    return JsonResponse({"user": user})


@csrf_exempt
def update_user_by_email(request, email):
    if request.method != "PUT":
        return JsonResponse({"error": "PUT required"}, status=405)

    user = UserDetails.objects.filter(email=email.lower()).first()
    if not user:
        return JsonResponse({"error": "User not found"}, status=404)

    data = json.loads(request.body.decode("utf-8") or "{}")

    # allow update username and/or password (email stays the identifier)
    if "username" in data:
        user.username = data["username"]
    if "password" in data:
        user.password = data["password"]

    user.save()
    return JsonResponse({"message": "Updated successfully"})


@csrf_exempt
def delete_user_by_email(request, email):
    if request.method != "DELETE":
        return JsonResponse({"error": "DELETE required"}, status=405)

    user = UserDetails.objects.filter(email=email.lower()).first()
    if not user:
        return JsonResponse({"error": "User not found"}, status=404)

    user.delete()
    return JsonResponse({"message": "Deleted successfully"})