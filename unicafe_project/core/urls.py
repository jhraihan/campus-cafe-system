from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_view, name='menu'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('my-orders/', views.my_orders_view, name='my_orders'),
    
    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # API
    path('api/checkout/', views.checkout_api, name='checkout_api'),
]