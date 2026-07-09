from django.urls import path
from . import views

urlpatterns = [
     path("", views.home, name="home"),
    path("register/",views.register,name="register"),
    path("login",views.login_user,name="login"),
    path("logout/", views.logout_user, name="logout"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("teacher-dashboard/", views.teacher_dashboard, name="teacher_dashboard"),
    path("student-dashboard/", views.student_dashboard, name="student_dashboard"),
]
