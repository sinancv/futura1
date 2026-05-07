from django.contrib import admin
from django.contrib.auth.models import User

from newapp import models

# Register your models here.
admin.site.register(models.Student)

admin.site.register(models.Collage)