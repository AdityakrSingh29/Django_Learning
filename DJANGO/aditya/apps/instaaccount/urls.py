
from django.urls import path
from . import views

urlpatterns = [

    path('login/',views.login),
    path('students/',views.students,name="students"),
    path('add-students/',views.add_student,name="add_student"),
    path('update-students/<int:id>/',views.update_student,name="update_student"),
    path('delete-students/<int:id>/',views.delete_student,name="delete_student")

]
