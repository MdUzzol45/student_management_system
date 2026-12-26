from django.urls import path
from .views import *

urlpatterns = [

    # The templates currently use static .html links, so provide matching
    # Django routes while keeping the cleaner slash routes above.
    path('',index, name='index_html'),
    path('about/',about, name='about_html'),
    path('academic/',academic, name='academic_html'),
    path('login/',login, name='login_html'),
    path('logout/', logout_view, name='logout'),
    path('register/',register, name='register_html'),
    path('student/',student, name='student_html'),
    path('teacher/',teacher, name='teacher_html'),
    path('result/',result, name='result_html'),
    path('history/',history_page, name='history_html'),
    path('notices/', notice_list, name='notices_html'),


    ]

