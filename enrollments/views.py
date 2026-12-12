
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages

from courses.models import Course
from .models import Enrollment
from .forms import StudentRegisterForm


def student_register(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'حساب کاربری شما ساخته شد.')
            return redirect('my_courses')
    else:
        form = StudentRegisterForm()

    return render(request, 'enrollments/register.html', {'form': form})


def student_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'با موفقیت وارد شدید.')
            return redirect('my_courses')
    else:
        form = AuthenticationForm()

    return render(request, 'enrollments/login.html', {'form': form})


@login_required
def student_logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect('course_list')

    return redirect('my_courses')


@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, pk=course_id)

    if request.method == 'POST':

        # بررسی ثبت‌نام قبلی دانشجو
        already_enrolled = Enrollment.objects.filter(
            student=request.user,
            course=course
        ).exists()

        if already_enrolled:
            messages.warning(
                request,
                'شما قبلاً در این دوره ثبت‌نام کرده‌اید.'
            )

        else:
            # شمارش تعداد دانشجویان ثبت‌نام‌شده
            enrolled_count = Enrollment.objects.filter(
                course=course
            ).count()

            # بررسی ظرفیت دوره
            if enrolled_count >= course.capacity:
                messages.error(
                    request,
                    'ظرفیت این دوره تکمیل شده است.'
                )

            else:
                Enrollment.objects.create(
                    student=request.user,
                    course=course
                )

                messages.success(
                    request,
                    'ثبت‌نام شما با موفقیت انجام شد.'
                )

    return redirect('course_detail', pk=course_id)


@login_required
def my_courses(request):
    enrollments = Enrollment.objects.filter(
        student=request.user
    ).select_related('course')

    return render(
        request,
        'enrollments/my_courses.html',
        {'enrollments': enrollments}
    )


@login_required
def cancel_enrollment(request, enrollment_id):
    enrollment = get_object_or_404(
        Enrollment,
        pk=enrollment_id,
        student=request.user
    )

    if request.method == 'POST':
        enrollment.delete()
        messages.success(request, 'ثبت‌نام شما لغو شد.')

    return redirect('my_courses')
