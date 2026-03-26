from django.shortcuts import render, redirect
from .models import Insta

def post(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        Insta.objects.create(
            username=username,
            password=password
        )
        return redirect("home")

    return render(request, "login.html")