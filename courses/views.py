
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.auth.decorators import user_passes_test

from .models import Course, CourseSession
from .forms import CourseForm, CourseSessionForm


# بررسی دسترسی مدیر یا مدرس
def is_manager(user):
    return user.is_authenticated and user.is_staff


def course_list(request):
    courses = Course.objects.all()

    query = request.GET.get('q', '').strip()

    if query:
        courses = courses.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(instructor__icontains=query)
        )

    sort_options = {
        'newest': '-created_at',
        'oldest': 'created_at',
        'cheapest': 'fee',
        'expensive': '-fee',
    }

    sort = request.GET.get('sort', 'newest')

    if sort not in sort_options:
        sort = 'newest'

    courses = courses.order_by(sort_options[sort])

    paginator = Paginator(courses, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'query': query,
        'sort': sort,
    }

    return render(request, 'courses/course_list.html', context)


@user_passes_test(is_manager, login_url='course_list')
def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()

    return render(request, 'courses/course_form.html', {'form': form})


def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.prefetch_related('sessions'),
        pk=pk
    )

    from enrollments.models import Enrollment

    enrolled_count = Enrollment.objects.filter(
        course=course
    ).count()

    remaining_capacity = max(
        course.capacity - enrolled_count,
        0
    )

    context = {
        'course': course,
        'enrolled_count': enrolled_count,
        'remaining_capacity': remaining_capacity,
    }

    return render(
        request,
        'courses/course_detail.html',
        context
    )


@user_passes_test(is_manager, login_url='course_list')
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)

        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)

    return render(
        request,
        'courses/course_form.html',
        {
            'form': form,
            'edit_mode': True,
            'course': course,
        }
    )


@user_passes_test(is_manager, login_url='course_list')
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        return redirect('course_list')

    return render(
        request,
        'courses/course_confirm_delete.html',
        {'course': course}
    )


# ثبت جلسه جدید برای یک دوره
@user_passes_test(is_manager, login_url='course_list')
def session_create(request, course_id):
    course = get_object_or_404(Course, pk=course_id)

    if request.method == 'POST':
        form = CourseSessionForm(request.POST)

        if form.is_valid():
            session = form.save(commit=False)
            session.course = course
            session.save()
            return redirect('course_detail', pk=course.pk)
    else:
        form = CourseSessionForm()

    return render(
        request,
        'courses/session_form.html',
        {'form': form, 'course': course}
    )


# ویرایش جلسه
@user_passes_test(is_manager, login_url='course_list')
def session_edit(request, session_id):
    session = get_object_or_404(CourseSession, pk=session_id)

    if request.method == 'POST':
        form = CourseSessionForm(
            request.POST,
            instance=session
        )

        if form.is_valid():
            form.save()
            return redirect(
                'course_detail',
                pk=session.course.pk
            )
    else:
        form = CourseSessionForm(instance=session)

    return render(
        request,
        'courses/session_form.html',
        {
            'form': form,
            'course': session.course,
            'edit_mode': True,
        }
    )


# حذف جلسه
@user_passes_test(is_manager, login_url='course_list')
def session_delete(request, session_id):
    session = get_object_or_404(
        CourseSession,
        pk=session_id
    )

    course = session.course

    if request.method == 'POST':
        session.delete()
        return redirect('course_detail', pk=course.pk)

    return render(
        request,
        'courses/session_confirm_delete.html',
        {
            'session': session,
            'course': course,
        }
    )


@user_passes_test(is_manager, login_url='course_list')
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        return redirect('course_list')

    return render(
        request,
        'courses/course_confirm_delete.html',
        {'course': course}
    )
