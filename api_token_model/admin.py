from django.contrib import admin

# Register your models here.
from .models import primary,secondary,student
admin.site.register(primary)
admin.site.register(secondary)
admin.site.register(student)
