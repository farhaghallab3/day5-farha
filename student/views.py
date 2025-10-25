from django.shortcuts import render
from django.http import HttpResponse
from .models import Student
from django.shortcuts import render, get_object_or_404, redirect
from track.models import Track
# Create your views here.
def handle_hello_request (request):
    response = HttpResponse ("<h1> Hello From Django </h1>")
    return response
def handle_hi_request(request):
    return HttpResponse("<h1>HI From Django</h1>")
def student_index(request):
    dict = {"Name" : "Ahmed" , "Age" : 25}
    return render (request , "student/index.html" , dict )
def student_global (request):
    return render (request , 'student/student_global.html')
def custom_page(request):
    return render (request , "index.html")
def students(request):
    students = Student.objects.all()
    return render (request , 'student/students.html' , {"students" : students})
def student_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']
        track = request.POST['track']
        track = Track.objects.get(id=track)
        Student.objects.create(name=name, age=age, track=track)
        return redirect('students')
    tracks = Track.objects.all()
    return render(request, 'student/student_form.html', {'tracks': tracks})

def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        track = request.POST['track']
        student.track = Track.objects.get(id=track)
        student.save()
        return redirect('students')
    tracks = Track.objects.all()
    return render(request, 'student/student_form.html', {'student': student, 'tracks': tracks})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

def add_student(request):
    tracks = Track.objects.all()
    if request.method == 'POST':
        name = request.POST['name']
        faculty = request.POST['faculty']
        age = request.POST['age']
        img = request.FILES.get('img')
        track = request.POST['track']
        track = Track.objects.get(id=track)
        Student.objects.create(name=name, faculty=faculty, age=age, img=img,track=track)
        return redirect('student_list')
    return render(request, 'student/student_form.html', {'tracks': tracks})
def student_edit(request, id):
    student = get_object_or_404(Student, id=id)
    tracks = Track.objects.all()

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.faculty = request.POST.get('faculty')
        student.age = request.POST.get('age') or None  
        track = request.POST.get('track')
        student.track = Track.objects.get(id=track) if track else None

        if 'img' in request.FILES:
            student.img = request.FILES['img']

        student.save()
        return redirect('student_list')

    return render(request, 'student/student_edit.html', {'student': student, 'tracks': tracks})
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student/students.html', {'students': students})

