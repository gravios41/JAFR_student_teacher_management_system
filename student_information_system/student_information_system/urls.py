from django.contrib import admin
from django.urls import include, path

from students import views as student_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', student_views.portal_home, name='portal_home'),
    path('students/', include('students.urls')),
    path('teachers/', include('teachers.urls')),
]
