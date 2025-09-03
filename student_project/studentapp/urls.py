from django.urls import path
from .views import student_list_api

urlpatterns = [
    path("students/", student_list_api, name="student_list_api"),
]
