from django.contrib import admin
from .models import Students 

class Studentadmin(admin.ModelAdmin):
     list_display=('name','email','mobileno','course')
admin.site.register(Students,Studentadmin)

# Register your models here.
