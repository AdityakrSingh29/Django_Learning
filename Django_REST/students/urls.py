from django.urls import path
from .views import StudentAPIView,StudentRetrieveAPIView,StudentCreateAPIView,StudentUpdateAPIView,StudentDestroyAPIView

urlpatterns = [
    path("", StudentAPIView.as_view(), name="student-api"),
      path(
        "student/<int:pk>/",
        StudentRetrieveAPIView.as_view(),
        name="student-detail"
    ),

     path(
        "create/",
        StudentCreateAPIView.as_view(),
        name="student-create"
    ),

    path(
        "update/<int:pk>/",
        StudentUpdateAPIView.as_view(),
        name="student-update"
    ),

        path(
        "delete/<int:pk>/",
        StudentDestroyAPIView.as_view(),
        name="student-delete"
    ),
]