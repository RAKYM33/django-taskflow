from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from tasks import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.task_list, name='task_list'),
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle_task'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('edit/<int:task_id>/', views.edit_task, name='edit_task'),
    path('register/', views.register, name='register'),
    path('boards/', views.board_list, name='board_list'),
    path('boards/<int:board_id>/', views.board_detail, name='board_detail'),
    path('boards/<int:board_id>/edit/', views.edit_board, name='edit_board'),
    path('boards/<int:board_id>/delete/', views.delete_board, name='delete_board'),
    path('columns/<int:column_id>/create-task/', views.create_task, name='create_task'),
    path('boards/<int:board_id>/add-member/', views.add_member, name='add_member'),
    path('tasks/<int:task_id>/move/', views.move_task, name='move_task'),
    path('boards/<int:board_id>/create-column/', views.create_column, name='create_column'),

    path('login/', auth_views.LoginView.as_view(
        template_name='tasks/login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]