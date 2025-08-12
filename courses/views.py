from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import User
from .forms import SignupForm

def index(request):
    users = User.objects.all()
    return render(request, 'courses/index.html', {'users': users})

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'User created successfully!')
            return redirect('index')
    else:
        form = SignupForm()
    return render(request, 'courses/signup.html', {'form': form})

from django.http import Http404

def student_detail(request, user_id):
    user = get_object_or_404(User, pk=user_id, role='student')
    try:
        student_profile = user.studentprofile
    except StudentProfile.DoesNotExist:
        raise Http404("Student profile does not exist for this user.")
    return render(request, 'courses/student_detail.html', {'student': student_profile})

def delete_student(request, user_id):
    user = get_object_or_404(User, pk=user_id, role='student')
    if request.method == 'POST':
        user.studentprofile.delete()
        messages.success(request, f'Student profile and progress deleted for {user.username}')
        return redirect('index')
    return render(request, 'courses/confirm_delete.html', {'student': user.studentprofile})
