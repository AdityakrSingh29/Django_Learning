from django.shortcuts import render
from . models import Student
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy

# Create your views here.
# def home(request):
#     # students=Student.objects.all()
#     # students = Student.objects.get(name="naman")
# #     students = Student.objects.filter(city="bihar")
# #     students = Student.objects.filter(
# #     city="Delhi",
# #     age=20
# # ) #multiple condition
#     #    students = Student.objects.exclude(city="Delhi") 
#        students = Student.objects.order_by("-age")
#        students = Student.objects.first()
#        students = Student.objects.last()
#        student_exists = Student.objects.filter(name="naman").exists()
#        print(student_exists)
#     #    return render(request,"home.html",{"students":students})
#        total_students = Student.objects.count()
#        return render(request, "home.html", {"total_students": total_students})
#     #    return render(request, "home.html", {"student_exists": student_exists})

class StudentListView(ListView):
    model=Student
    template_name = "student_list.html"
    context_object_name = "students"

class StudentDetailView(DetailView):
    model = Student
    context_object_name = "student"
    template_name = "student_detail.html"


class StudentCreateView(CreateView):
    model = Student
    fields = ["name", "age", "city"]
    template_name = "student_form.html"
    success_url = reverse_lazy("student-list")

class StudentUpdateView(UpdateView):
    model = Student
    fields = ["name", "age", "city"]
    template_name = "student_form.html"
    success_url = reverse_lazy("student-list")

class StudentDeleteView(DeleteView):
    model = Student
    template_name = "student_confirm_delete.html"
    success_url = reverse_lazy("student-list")