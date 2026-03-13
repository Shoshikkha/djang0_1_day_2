from django.urls import path
from .views import emp_list, emp_create, emp_update, emp_delete


urlpatterns = [
    path('', emp_list, name = 'emp_list'),
    path('create/', emp_create, name='emp_create'),
    path('update/<int:pk>', emp_update, name = 'emp_update'),
    path('delete/<int:pk>', emp_delete, name = 'emp_delete'),

]
