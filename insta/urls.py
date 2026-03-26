from django.urls import path

from insta import views

urlpatterns = [
    path('login/', views.post, name='home'),
]