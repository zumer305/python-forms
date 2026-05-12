from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_student, name='create'),
    path('list/', views.list_students, name='list'),
]