

from django.urls import path
from . import views

app_name = 'student' 

urlpatterns = [
    path('', views.student_list),
    path('create/', views.student_create_update ,name='student_create'),
    path('update/<int:id>/', views.student_create_update, name='student_update'),
    path('delete/<int:id>/', views.student_delete , name='student_delete'),
]
