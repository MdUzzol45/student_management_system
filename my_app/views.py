
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Max
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator

from .models import *


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('index_html')

        messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'Logout successful!')
    return redirect('login_html')


def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')

        if password != confirm_password:
            messages.error(request, 'Password does not match')
            return redirect('register_html')

        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already exists')
            return redirect('register_html')

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        Profile.objects.create(user=user, role=role)

        messages.success(request, 'Registration successful. Please login.')
        return redirect('login_html')

    return render(request, 'register.html')






@login_required(login_url='login_html')
def index(request):
    notices = Notice.objects.filter(
        is_active=True
    ).order_by('-date')[:1]

    total = Student.objects.count()
    teachertotal = Teacher.objects.count()

    statistics = SchoolStatistics.objects.first()

    context = {
        'notices': notices,
        'total': total,
        'teachertotal': teachertotal,
        'statistics': statistics,
    }

    return render(request, 'index.html', context)

def notice_list(request):
    notices = Notice.objects.filter(is_active=True).order_by('-id')

    paginator = Paginator(notices, 2)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'notices.html', {
        'page_obj': page_obj
    })



@login_required(login_url='login_html')
def about(request):
    sob=Teacher.objects.all()
    paginator = Paginator(sob, 4)
    sob = paginator.get_page(request.GET.get('page'))
    context={
        'sob':sob,
    }
    return render(request, 'about.html',context)


@login_required(login_url='login_html')
def academic(request):
    return render(request, 'academic.html')


@login_required(login_url='login_html')
def student(request):
    students = Student_all.objects.annotate(
        best_gpa=Max('results__gpa')
    )

    top_students = list(
        students.filter(best_gpa__isnull=False)
        .order_by('-best_gpa', 'roll')[:4]
    )

    top_ids = [s.pk for s in top_students]

    other_students = students.exclude(
        pk__in=top_ids
    ).order_by('student_class', 'roll')

    students_data = {}

    for s in list(top_students) + list(other_students):
        students_data[s.pk] = {
            'name': s.name,
            'cls': s.student_class,
            'section': s.section,
            'roll': str(s.roll),
            'gpa': f"{s.best_gpa:.2f}" if s.best_gpa is not None else '',
            'guardian': s.guardian,
            'about': s.about,
        }

    context = {
        'top_students': top_students,
        'other_students': other_students,
        'students_data': students_data,
    }

    return render(request, 'student.html', context)


@login_required(login_url='login_html')
def teacher(request):
    faculties = []

    for value, label in Teacher.DEPERTMENT:
        faculties.append({
            'name': label,
            'teachers': Teacher.objects.filter(department=value)
        })

    return render(request, 'teacher.html', {
        'faculties': faculties
    })
    
    
    
    
    
@login_required(login_url='login_html')
def history_page(request):
    history = History.objects.filter(is_active=True)
    return render(request, 'history.html', {'history': history})


@login_required(login_url='login_html')
# def indextatistics(request):
#     statistics = SchoolStatistics.objects.first()
#     return render(request, 'index.html', {'statistics': statistics})


@login_required(login_url='login_html')
def result(request):
    roll = request.GET.get('roll', '').strip()
    department = request.GET.get('department', '').strip()
    semester = request.GET.get('semester', '').strip()
    passing_year = request.GET.get('passing_year', '').strip()

    searched = any([roll, department, semester, passing_year])
    results = Result.objects.select_related('student', 'student__department')

    if searched:
        if roll:
            results = results.filter(student__roll=roll)
        if department:
            results = results.filter(student__department__name=department)
        if semester:
            results = results.filter(semester=semester)
        if passing_year.isdigit():
            results = results.filter(passing_year=int(passing_year))
    else:
        latest_year = Result.objects.aggregate(y=Max('passing_year'))['y']
        if latest_year:
            results = results.filter(passing_year=latest_year)
        else:
            results = results.none()

    results = results.order_by('student__roll')

    context = {
        'results': results,
        'searched': searched,
        'departments': Department.objects.all(),
        'selected_department': department,
        'selected_semester': semester,
        'passing_year': passing_year,
        'roll': roll,
    }

    return render(request, 'result.html', context)


