from django.db import models

# Create your models here.

class Student(models.Model):
   image = models.ImageField(upload_to='student_info/', null=True, blank=True)
   name = models.CharField(max_length=150)
   contact = models.IntegerField(max_length=11)

   created_at = models.DateTimeField(auto_now_add=True)

   def __str__(self):
      return self.name