from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.TextField()
    student_id = models. CharField ( "max_length= 15 unique=True" )
    is_present = models.BooleanField(default= False)
    date = models.DateField()
