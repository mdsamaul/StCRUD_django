
from django.urls import include, path

from  django.contrib import admin
app_name = 'student' 
urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/', include('student.urls')),
]
