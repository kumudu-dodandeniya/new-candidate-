from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),

    path('post/<int:position_id>/', views.post_dashboard, name='post_dashboard'),

    path('post/<int:position_id>/add/', views.add_employee, name='add_employee'),

    path('post/<int:position_id>/manage/', views.manage_employee, name='manage_employee'),

    path('employee/delete/<int:id>/', views.delete_employee, name='delete_employee'),
]
