from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from students.models import Student
from students.permissions import can_manage_teachers

from .forms import TeacherForm
from .models import Teacher, next_teacher_id


@login_required
def teacher_landing(request):
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_courses = (
        Student.objects.exclude(course='')
        .values('course')
        .distinct()
        .count()
    )
    total_departments = (
        Teacher.objects.exclude(department='')
        .values('department')
        .distinct()
        .count()
    )
    return render(
        request,
        'teachers/landing.html',
        {
            'total_students': total_students,
            'total_teachers': total_teachers,
            'total_courses': total_courses,
            'total_departments': total_departments,
        },
    )


@login_required
def teacher_create(request):
    if not can_manage_teachers(request.user):
        messages.warning(request, 'Only administrators can add teacher records.')
        return redirect('teacher_list')
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm()

    return render(
        request,
        'teachers/teacher_form.html',
        {
            'form': form,
            'next_teacher_id': next_teacher_id(),
            'title': 'Add Teacher',
        },
    )


@login_required
def teacher_update(request, pk):
    if not can_manage_teachers(request.user):
        messages.warning(request, 'Only administrators can edit teacher records.')
        return redirect('teacher_list')
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect('teacher_list')
    else:
        form = TeacherForm(instance=teacher)

    return render(
        request,
        'teachers/teacher_form.html',
        {
            'form': form,
            'next_teacher_id': teacher.teacher_id,
            'title': 'Update Teacher',
        },
    )


@login_required
def teacher_delete(request, pk):
    if not can_manage_teachers(request.user):
        messages.warning(request, 'Only administrators can delete teacher records.')
        return redirect('teacher_list')
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_confirm_delete.html', {'teacher': teacher})


@login_required
def teacher_list(request):
    teachers = Teacher.objects.all()
    search_query = request.GET.get('q', '').strip()
    department_filter = request.GET.get('department', '').strip()

    if search_query:
        teachers = teachers.filter(
            Q(teacher_id__icontains=search_query)
            | Q(first_name__icontains=search_query)
            | Q(last_name__icontains=search_query)
            | Q(email__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(contact_number__icontains=search_query)
        )
    if department_filter:
        teachers = teachers.filter(department=department_filter)

    departments = Teacher.objects.order_by('department').values_list('department', flat=True).distinct()
    result_count = teachers.count()
    teachers = Paginator(teachers, 10).get_page(request.GET.get('page'))
    return render(
        request,
        'teachers/teacher_list.html',
        {
            'teachers': teachers,
            'search_query': search_query,
            'department_filter': department_filter,
            'departments': departments,
            'total_teachers': Teacher.objects.count(),
            'total_departments': departments.count(),
            'result_count': result_count,
        },
    )
