from django.urls import path
from .views import *

urlpatterns = [
    path('',homePage,name='home'),
    path('dept/',deptAddPage,name='dept'),
    path('doctor/',doctorAddPage,name='doctor'),
    path('patient/',patientAddPage,name='patient'),
]
