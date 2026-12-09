from django.contrib import admin
from django.urls import include, path

from teachers import views as teacher_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', teacher_views.teacher_landing, name='portal_home'),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
]
