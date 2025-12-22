from django.contrib import admin
from django.urls import path
from hotel import views
from django.shortcuts import redirect


def redirect_to_login(request):
    return redirect('login')


urlpatterns = [
    path('', redirect_to_login, name='root_redirect'),
    path('home/', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('guest-services/', views.guest_services_view, name='guest_services'),

    path('manager/clients/', views.manager_clients_view, name='manager_clients'),
    path('manager/services/', views.manager_services_view, name='manager_services'),
    path('manager/rooms/', views.manager_rooms_view, name='manager_rooms'),
    path('manager/set-service/', views.set_service_view, name='set_service'),
]