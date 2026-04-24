from django.shortcuts import render, redirect
from .models import *
from .form import *

# Create your views here.

def homePage(req):
    patient = PatientModel.objects.all()
    doctor = DoctorModel.objects.all()
    context = {
        'patient': patient,
        'doctor': doctor
    }
    

    return render(req, 'pages/home.html', context)


def deptAddPage(req):
    form = DepartmentForm()
    if req.method == 'POST':
        form = DepartmentForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('dept')
        
    data = DepartmentModel.objects.all()
    context = {
        'form': form,
        'dept': data
    }
    return render(req, 'pages/department.html', context) 


def doctorAddPage(req):
    form = DoctorForm()
    if req.method == 'POST':
        form = DoctorForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        
    context = {
        'form': form,
    }
    return render(req, 'pages/doctor.html', context)


def patientAddPage(req):
    form = PatientForm()
    if req.method == 'POST':
        form = PatientForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        
   
    context = {
        'form': form,
    }
    return render(req, 'pages/patient.html', context)