from django.contrib import admin

# Register your models here.

from .models import Student

@admin.register(Student)

class StudentAdmin(admin.ModelAdmin):

    list_display = ('image', 'name', 'contact')
    search_fields = ('name', 'contact')
