from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

# CREATE
def create_student(request):
    form = StudentForm()

    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list')

    return render(request, 'create.html', {'form': form})


# LIST
def list_students(request):
    students = Student.objects.all()
    return render(request, 'list.html', {'students': students})