from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signup/', views.signup, name='signup'),
    path('student/<int:user_id>/', views.student_detail, name='student_detail'),
    path('student/<int:user_id>/delete/', views.delete_student, name='delete_student'),
]
