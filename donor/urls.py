from django.urls import path
from . import views

urlpatterns = [
    path('', views.donor_login, name='donor_login'),
    path('register/', views.donor_register, name='donor_register'),
    path('dashboard/', views.donor_dashboard, name='donor_dashboard'),
    path('donate/', views.make_donation, name='make_donation'),
    path('logout/', views.donor_logout, name='donor_logout'),
    path('donation-success/', views.donation_success, name='donation_success'),
    path('history/', views.donation_history, name='donation_history'),
    path('logout/', views.logout_view, name='logout'),
    path('donation-analytics/', views.donation_analytics, name='donation_analytics'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]
