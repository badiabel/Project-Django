from django.db import models

class Department(models.Model):
    choix = [
        ('IT','Information technology'),
        ('MKT','Marketing'),
        ('ADT','Audit')
    ]
    
    dept = models.CharField(max_length=100,choices = choix)
    

    def __str__(self):
        return f'{self.dept}'


class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    date_joined = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
