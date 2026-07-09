from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Student

# Create your views here.
def login(request):
    return HttpResponse("welecome to login page")

def students(request):
    students=Student.objects.all()
    return render(request,"student_list.html",{"students":students})

def add_student(request):
    if request.method=="POST":
        name=request.POST.get('name')
        print(name)
        email=request.POST.get('email')
        age=request.POST.get('age')
        image=request.FILES.get('image')
        branch=request.POST.get('branch')

        student=Student(
            name=name,
            email=email,
            age=age,
            image=image,
            branch=branch
        )
        student.save()
        return redirect('students')
    return render(request,"add_students.html")

def update_student(request,id):
    student=Student.objects.filter(id=id).first()
    if request.method=="POST":
        name=request.POST.get('name')
        print(name)
        email=request.POST.get('email')
        age=request.POST.get('age')
        image=request.FILES.get('image')
        branch=request.POST.get('branch')
        student.name=name
        student.email=email
        student.age=age
        if image:
            student.image=image
        student.branch=branch
        student.save()
        return redirect('students')
    return render(request,"update_student.html",{"student":student})

def delete_student(request,id):
     student=Student.objects.filter(id=id).first()
     student.delete()
     return redirect("students")
