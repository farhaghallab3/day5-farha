
from django.urls import path 
from student.views import *

urlpatterns = [
    path("hello" ,handle_hello_request ),
    path('hi', handle_hi_request),
    path ('student_index' , student_index , name='student_index'),
    path ('student_global' , student_global),
    path ('custom_page' , custom_page),
    path ('' , students),
    path('create/', student_create, name='student_create'),
    path('edit/<int:id>/', student_edit, name='student_edit'),
    path('add_student/', add_student, name='add_student'),
    path('student_list/', student_list, name='student_list'),
    path("delete/<int:id>/", student_delete, name="student_delete"),
    

]
