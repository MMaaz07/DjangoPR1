from django.shortcuts import render
from .models import Students
# Create your views here.
def about(request):
    return render(request,'about.html')

def users(request):
    Student_data= Students.objects.all()
    return render(request, 'showUsers.html',{'Student_data':Student_data})