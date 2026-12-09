from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

from teachers import views as teacher_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='teachers/login.html',
            redirect_authenticated_user=True,
        ),
        name='login',
    ),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('', teacher_views.teacher_landing, name='portal_home'),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
]
