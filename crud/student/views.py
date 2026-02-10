from django.shortcuts import redirect, render
from .models import Student
# Create your views here.


def student_list(request):
    students = Student.objects.all()

    return render(request, 'student/index.html', {'students': students})


def student_create_update(request, id=None):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        email = request.POST.get('email')

        if id:
            student = Student.objects.get(id=id)
            student.name = name
            student.age = age
            student.email = email
            student.save()
        else:
            Student.objects.create(name=name, age=age, email=email)
        
        return redirect('/student')

    return render(request, 'student/CreateUpdate.html', {'student': Student.objects.get(id=id) if id else None})


def student_delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/student')