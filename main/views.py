from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})


def add_record(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm()

    return render(request, 'add.html', {'form': form})


def edit_record(request, id):
    student = get_object_or_404(Student, id=id)
    
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = StudentForm(instance=student)

    return render(request, 'edit.html', {'form': form})


def delete_record(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('home')
