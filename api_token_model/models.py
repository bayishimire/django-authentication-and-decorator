from django.db import models

# Create your models here.
class education(models.Model):
    created_at=models.DateField(auto_now=True)
    date=models.DateField(auto_now_add=True)

class primary(education):
    location=models.CharField(max_length=500)
    name=models.CharField(max_length=500)
    country=models.CharField(max_length=500)
    year=models.IntegerField()
    
    def __str__(self):
        return (f" name of primary is {self.name} and {self.year} and date was createdis {self.date}")
    
    
class secondary(education):
    location=models.CharField(max_length=500)
    name=models.CharField(max_length=500)
    country=models.CharField(max_length=500)
    year=models.IntegerField()
    
    def __str__(self):
        return (f" name of primary is {self.name} and {self.year} and date was createdis {self.date}")
class student(education):
    location=models.CharField(max_length=500)
    name=models.CharField(max_length=500)
    country=models.CharField(max_length=500)
    year=models.IntegerField()
    
    def __str__(self):
        return (f" name of primary is {self.name} and {self.year} and date was createdis {self.date}")
