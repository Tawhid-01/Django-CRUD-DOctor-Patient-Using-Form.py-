from django.db import models

# Create your models here.
class DepartmentModel(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
   
class DoctorModel(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    email = models.EmailField()

    department = models.ForeignKey(DepartmentModel, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class PatientModel(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    disease = models.CharField(max_length=100)
    admitted_date = models.DateField(auto_now_add=True)
    doctor = models.ForeignKey(DoctorModel, on_delete=models.CASCADE)

    def __str__(self):
        return self.name