from django.shortcuts import render, redirect, get_object_or_404
from .models import Track

def track_list(request):
    tracks = Track.objects.all()
    return render(request, 'track/track_list.html', {'tracks': tracks})

def show_students(request, track):
    from student.models import Student
    track = get_object_or_404(Track, id=track)
    students = Student.objects.filter(track=track)
    return render(request, 'track/show_students.html', {'track': track, 'students': students})

def track_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        Track.objects.create(name=name)
        return redirect('track_list')
    return render(request, 'track/track_form.html')

def track_edit(request, id):
    track = get_object_or_404(Track, id=id)
    if request.method == 'POST':
        track.name = request.POST['name']
        track.save()
        return redirect('track_list')
    return render(request, 'track/track_form.html', {'track': track})

def track_delete(request, id):
    track = get_object_or_404(Track, id=id)
    track.delete()
    return redirect('track_list')
