from django.db import models
class Emp(models.Model):
    name=models.CharField(max_length=15)
    sal=models.IntegerField()
    details=models.TextField()
    def __str__(self):
        return self.name+' '+str(self.sal)+' '+self.details
class Student(models.Model):
    name=models.CharField(max_length=20)
    branch=models.CharField(max_length=5)
    year=models.IntegerField()
    def __str__(self):
        return self.name+' '+str(self.year)+' '+self.branch