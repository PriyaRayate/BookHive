from django.contrib import admin
from .models import Register

# Register your models here.
@admin.register(Register)
class RegModelAdmin(admin.ModelAdmin):
    list_display=['name','email','password']

    
