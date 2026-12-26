"""Custom admin panel (staff only) at /panel/"""
from functools import wraps

from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import ProtectedError, Q
from django.forms import DateInput, modelform_factory
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import path

from .models import (Department, History, Notice, Profile, Result,
                     SchoolStatistics, Student, Student_all, Teacher)

# url key: (model, label, list columns, search fields)
SECTIONS = {
    'students': (Student_all, 'Students', ['name', 'roll', 'student_class', 'department'], ['name', 'student_class']),
    'teachers': (Teacher, 'Teachers', ['name', 'designation', 'department', 'phone'], ['name', 'email']),
    'results': (Result, 'Results', ['student', 'semester', 'passing_year', 'gpa'], ['student__name']),
    'notices': (Notice, 'Notices', ['title', 'date', 'is_active'], ['title', 'description']),
    'departments': (Department, 'Departments', ['name'], ['name']),
    'history': (History, 'History', ['title', 'year', 'is_active'], ['title', 'description']),
    'statistics': (SchoolStatistics, 'Statistics', ['students', 'teachers', 'years_experience'], []),
    'enrolments': (Student, 'Student IDs', ['student_id', 'name', 'roll', 'semester'], ['student_id', 'name']),
    'profiles': (Profile, 'User roles', ['user', 'role'], ['user__username']),
}


def staff_only(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path(), 'login_html')
        if not request.user.is_staff:
            raise PermissionDenied
        return view(request, *args, **kwargs)
    return wrapper


def section(request, key, action):
    """Return the section, after checking the staff member's model permission."""
    if key not in SECTIONS:
        raise Http404
    meta = SECTIONS[key][0]._meta
    if not request.user.has_perm(f'{meta.app_label}.{action}_{meta.model_name}'):
        raise PermissionDenied
    return SECTIONS[key]


def render_panel(request, template, context):
    context['nav'] = [(k, v[1]) for k, v in SECTIONS.items()]
    return render(request, f'panel/{template}.html', context)


@staff_only
def home(request):
    cards = [(k, v[1], v[0].objects.count()) for k, v in SECTIONS.items() if k != 'statistics']
    return render_panel(request, 'home', {'cards': cards})


@staff_only
def item_list(request, key):
    model, label, columns, search = section(request, key, 'view')
    items = model.objects.all()
    if not items.ordered:
        items = items.order_by('-pk')
    q = request.GET.get('q', '').strip()
    if q and search:
        query = Q()
        for field in search:
            query |= Q(**{f'{field}__icontains': q})
        items = items.filter(query)
    page = Paginator(items, 15).get_page(request.GET.get('page'))
    rows = [(obj.pk, [getattr(obj, c) for c in columns]) for obj in page]
    headers = [model._meta.get_field(c).verbose_name.capitalize() for c in columns]
    return render_panel(request, 'list', {
        'key': key, 'label': label, 'headers': headers, 'rows': rows,
        'page': page, 'q': q, 'searchable': bool(search),
    })


@staff_only
def item_form(request, key, pk=None):
    model, label, _, _ = section(request, key, 'change' if pk else 'add')
    obj = get_object_or_404(model, pk=pk) if pk else None
    widgets = {'date': DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')} if model is Notice else None
    Form = modelform_factory(model, fields='__all__', widgets=widgets)
    form = Form(request.POST or None, request.FILES or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Saved.')
        return redirect('panel_list', key=key)
    return render_panel(request, 'form', {'key': key, 'label': label, 'form': form, 'obj': obj})


@staff_only
def item_delete(request, key, pk):
    model, label, _, _ = section(request, key, 'delete')
    obj = get_object_or_404(model, pk=pk)
    if request.method == 'POST':
        try:
            obj.delete()
            messages.success(request, 'Deleted.')
        except ProtectedError:
            messages.error(request, 'Cannot delete: other records still use this item.')
        return redirect('panel_list', key=key)
    return render_panel(request, 'delete', {'key': key, 'label': label, 'obj': obj})


urlpatterns = [
    path('', home, name='panel_home'),
    path('<slug:key>/', item_list, name='panel_list'),
    path('<slug:key>/add/', item_form, name='panel_add'),
    path('<slug:key>/<int:pk>/edit/', item_form, name='panel_edit'),
    path('<slug:key>/<int:pk>/delete/', item_delete, name='panel_delete'),
]