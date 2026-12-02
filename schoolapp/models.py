from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100)
    descriptions = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name

class Teacher(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Groupe(models.Model):
    name = models.CharField(max_length=50)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.name} ({self.year})"

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    groupe = models.ForeignKey(Groupe, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} ({self.year})"