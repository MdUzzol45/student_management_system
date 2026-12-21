from django.shortcuts import render

# Create your views here.


def index(request):
    
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def academic(request):
    return render(request, 'academic.html')

def login(request):
    return render(request, 'login.html')

def student(request):
    return render(request, 'student.html')

def teacher(request):
    return render(request, 'teacher.html')

def result(request):
    return render(request, 'result.html')