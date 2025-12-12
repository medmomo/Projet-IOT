from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_measure),
    path('all/', views.list_measures),
    path('latest/', views.latest_measure),
    path('history/', views.measure_history),
    path('dashboard/', views.dashboard),
    path("", views.dashboard, name="dashboard"),
]
