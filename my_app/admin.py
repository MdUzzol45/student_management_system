from django.contrib import admin
from .models import Department, Teacher, Student, Result
from .models import Profile
from .models import *




# admin.site.register(Department)




# Register your models here.

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'designation', 'department', 'email', 'phone')
    search_fields = ('name', 'email')


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'name', 'roll', 'group', 'semester')
    list_filter = ('department', 'semester')
    search_fields = ('name', 'student_id')


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'semester', 'passing_year', 'gpa')
    list_filter = ('semester', 'passing_year')
    search_fields = ('student__name', 'student__roll')
    
    

@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'year', 'is_active','name')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')
    
@admin.register(SchoolStatistics)
class SchoolStatisticsAdmin(admin.ModelAdmin):

    list_display = (
        'students',
        'teachers',
        'years_experience',
    )

@admin.register(Student_all)
class Student_allAdmin(admin.ModelAdmin):
    list_display = (
       
        'name',
        'roll',
        'student_class',
        'section',
        'department',
    )

    list_filter = ('student_class', 'department')

    search_fields = ('name', 'student_id')
    
    

admin.site.register(Profile)



@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'is_active', 'created_at')
    list_filter = ('is_active', 'date')
    search_fields = ('title', 'description')
    date_hierarchy = 'date'
    
admin.site.register(Group)