from django.urls import path
from .views import (
    StudentListView,
    StudentDetailView,
    StudentCreateView,
    StudentUpdateView,StudentDeleteView
)

urlpatterns = [
    path("", StudentListView.as_view(), name="student-list"),

    path(
        "student/<int:pk>/",
        StudentDetailView.as_view(),
        name="student-detail"
    ),

    path(
        "add/",
        StudentCreateView.as_view(),
        name="student-add"
    ),

    path(
        "update/<int:pk>/",
        StudentUpdateView.as_view(),
        name="student-update"
    ),

    path(
    "delete/<int:pk>/",
    StudentDeleteView.as_view(),
    name="student-delete"
),
]