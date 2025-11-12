from django.shortcuts import render, redirect
from .models import Student

def indexpage(request):
    students = Student.objects.all()
    context = {'students': students}
    return render(request, 'indexpage.html', context)

def addpage(request):
    if request.method == 'POST':
        body = request.POST
        student_number = body.get('Number')
        student_name = body.get('name')
        status = body.get('attendance_status')

        student = Student()
        student.student_id = student_number
        student.name = student_name
        student.is_present = (status == 'present')
        student.save()

        return redirect('/')

    return render(request, 'addpage.html')