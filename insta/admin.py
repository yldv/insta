from django.contrib import admin

from insta.models import Insta


# Register your models here.


@admin.register(Insta)
class InstaAdmin(admin.ModelAdmin):
    list_display = ('username', )