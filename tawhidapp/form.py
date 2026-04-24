from django import forms
from .models import *


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = DepartmentModel
        fields = '__all__'

class DoctorForm(forms.ModelForm):
    class Meta:
        model = DoctorModel
        fields = '__all__'


class PatientForm(forms.ModelForm):
    class Meta:
        model = PatientModel
        fields = [ "name", "age", "disease", "doctor" ]