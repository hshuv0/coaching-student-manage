from django.shortcuts import get_object_or_404, render, redirect

from .models import Student

# Create your views here.

def home(request):
    return render(request, 'index.html')
    
def add_student(request):

    if request.method == 'POST':
        Student.objects.create(
            image=request.FILES.get("image"),
            name=request.POST.get("name"),
            contact=request.POST.get("contact"),
        )
        return redirect("all_student")

    return render(request, 'students/add_student.html')

def all_student(request):

    data = Student.objects.all()

    context = {
        "students" : data
    }
    return render(request, 'students/all_student.html', context)

def edit_student(request, id):
    data= get_object_or_404(Student, id=id)
    context= {
        "student": data,
    }

    return render(request, 'student/edit_student.html', context)
