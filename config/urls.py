from django.contrib import admin
from django.urls import path, include
from sensors import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # ---------------------
    # API REST
    # ---------------------
    path('api/', include('sensors.urls')),

    # ---------------------
    # Pages HTML
    # ---------------------
    path('', views.dashboard, name="dashboard"),
    path('temperature/history/', views.temperature_history, name="temperature_history"),
    path('humidity/history/', views.humidity_history, name="humidity_history"),
    path('alerts/', views.alerts, name="alerts"),
    path('tickets/', views.tickets, name="tickets"),
    path('audit/', views.audit_log, name="audit_log"),
    path("export/csv/", views.export_csv, name="export_csv"),

]
