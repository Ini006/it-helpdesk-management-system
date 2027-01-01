from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create_ticket/', views.create_ticket, name='create_ticket'),
    path('cancel_ticket/<int:ticket_id>/', views.cancel_ticket, name='cancel_ticket'),
    path('assign_ticket/<int:ticket_id>/', views.assign_ticket, name='assign_ticket'),
    path('resolve_ticket/<int:ticket_id>/', views.resolve_ticket, name='resolve_ticket'),
    path('ticket_detail/<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),
]