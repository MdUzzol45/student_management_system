from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('academic/', views.academic, name='academic'),
    path('login/', views.login, name='login'),
    path('student/', views.student, name='student'),
    path('teacher/', views.teacher, name='teacher'),
    path('result/', views.result, name='result'),
]