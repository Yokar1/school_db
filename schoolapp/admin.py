from django.contrib import admin
from .models import Subject, Teacher, Groupe, Student

admin.site.register(Subject)
admin.site.register(Teacher)
admin.site.register(Groupe)
admin.site.register(Student)