from django.utils import timezone
from django.db import models
from django.contrib.auth.models import User

from django.core.validators import MinValueValidator, MaxValueValidator




# Create your models here.



SEMESTER_CHOICES = [
    ('1st', '1st'), ('2nd', '2nd'), ('3rd', '3rd'), ('4th', '4th'),
    ('5th', '5th'), ('6th', '6th'), ('7th', '7th'), ('8th', '8th'),
]
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    name = models.CharField(max_length=150)
    designation = models.CharField(max_length=100, blank=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='teachers'
    )

    chobi = models.ImageField(upload_to='teachers/', null=True, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    qualification = models.CharField(max_length=150, blank=True)
    joined = models.DateField(null=True, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Group(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name    
    
class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    roll = models.PositiveIntegerField()
    name = models.CharField(max_length=150)
    department = models.ForeignKey(Department, on_delete=models.PROTECT)
    semester = models.CharField(max_length=3, choices=SEMESTER_CHOICES)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    group = models.ForeignKey(
        Group,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    def __str__(self):
        return f"{self.name} ({self.student_id})"



    




# HOME

class History(models.Model):
    title = models.CharField(max_length=200, blank=True, default='')
    description = models.TextField(blank=True, default='')
    year = models.CharField(max_length=20, blank=True, null=True)
    image = models.ImageField(upload_to='history/', blank=True, null=True)
    name=models.CharField(max_length=50,null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.title
    
    

class SchoolStatistics(models.Model):
    students = models.PositiveIntegerField(default=1500)
    teachers = models.PositiveIntegerField(default=60)
    years_experience = models.PositiveIntegerField(default=25)
    def __str__(self):
        return "School Statistics"
    
    
    
    
    
    
    # student


class Student_all(models.Model):
    name = models.CharField(max_length=150)
    roll = models.PositiveIntegerField()
    student_class = models.CharField(max_length=30, blank=True)
    section = models.CharField(max_length=50, blank=True)

    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    guardian = models.CharField(max_length=150, blank=True)
    about = models.TextField(blank=True)
    photo = models.ImageField(upload_to='students/', blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.name}"
    
    
class Result(models.Model):
    student = models.ForeignKey(
        Student_all,
        on_delete=models.CASCADE,
        related_name='results'
    )
    semester = models.CharField(max_length=3, choices=SEMESTER_CHOICES)
    passing_year = models.PositiveIntegerField()
    gpa = models.DecimalField(max_digits=3, decimal_places=2)

    class Meta:
        unique_together = ('student', 'semester', 'passing_year')

    def __str__(self):
        return f"{self.student.name} - {self.semester} - {self.gpa}"





class Profile(models.Model):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    def __str__(self):
        return self.user.username
    
    
    
    
    
    # notice

class Notice(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.title} ({self.date})"    


class AcademicProgram(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(
    Department,
    on_delete=models.CASCADE,
    related_name='programs',
    null=True,
    blank=True
)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()

    def __str__(self):
        return self.name

    