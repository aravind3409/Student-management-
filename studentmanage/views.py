from django.shortcuts import render, redirect, get_object_or_404
from .models import Students

# READ - List students
def student_list(request):
    students = Students.objects.all()
    return render(request, 'student/stu_list.html', {'students': students})

# CREATE - Add student
def student_add(request):
    if request.method == "POST":
        Students.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            mobileno=request.POST['mobileno'],
            course=request.POST['course']
        )
        return redirect('student_list')
    return render(request, 'student/stu_form.html', {'title': 'Add Student'})

# UPDATE - Edit student
def student_edit(request, id):
    student = get_object_or_404(Students, id=id)
    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.mobileno = request.POST['mobileno']
        student.course = request.POST['course']
        student.save()
        return redirect('student_list')

    return render(request, 'student/stu_form.html', {
        'student': student,
        'title': 'Edit Student'
    })

# DELETE - Delete student
def student_delete(request, id):
    student = get_object_or_404(Students, id=id)
    student.delete()
    return redirect('student_list')
