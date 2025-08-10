from django.contrib import admin

from .models import User

@admin.register(User)
class Useradmin(admin.ModelAdmin):
    list_display = ["mobile","password","name","email","profile_pic","is_active","is_staff"]

