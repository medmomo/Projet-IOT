from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from .models import Measure
from .serializers import MeasureSerializer

import csv
from django.http import HttpResponse
# -----------------------------
# 1️⃣  Ajouter une mesure (POST)
# -----------------------------
@api_view(['POST'])
def add_measure(request):
    data = {
        "sensor_id": request.data.get("sensor_id"),
        "temperature": request.data.get("temp"),
        "humidity": request.data.get("hum")
    }

    serializer = MeasureSerializer(data=data)

    if serializer.is_valid():
        serializer.save()
        return Response({"status": "ok", "message": "measure saved"})

    return Response(serializer.errors, status=400)


# -----------------------------
# 2️⃣  Lister toutes les mesures (GET)
# -----------------------------
@api_view(['GET'])
def list_measures(request):
    measures = Measure.objects.all().order_by('-timestamp')
    serializer = MeasureSerializer(measures, many=True)
    return Response(serializer.data)


# -----------------------------
# 3️⃣  Récupérer la dernière mesure
# -----------------------------
@api_view(['GET'])
def latest_measure(request):
    last = Measure.objects.order_by('-timestamp').first()

    if not last:
        return Response({"error": "No data"}, status=404)

    return Response(MeasureSerializer(last).data)


# -----------------------------
# 4️⃣  Historique filtré
#     /api/history/?sensor=1&limit=50
# -----------------------------
@api_view(['GET'])
def measure_history(request):
    sensor = request.GET.get("sensor", None)
    limit = int(request.GET.get("limit", 50))

    queryset = Measure.objects.all()

    if sensor:
        queryset = queryset.filter(sensor_id=sensor)

    queryset = queryset.order_by('-timestamp')[:limit]

    serializer = MeasureSerializer(queryset, many=True)
    return Response(serializer.data)


# -----------------------------
# 5️⃣  Dashboard HTML
# -----------------------------
def dashboard(request):
    return render(request, "dashboard.html")


def humidity_history(request):

    start = request.GET.get("start")
    end = request.GET.get("end")

    measures = Measure.objects.all().order_by("timestamp")

    if start:
        measures = measures.filter(timestamp__date__gte=start)
    if end:
        measures = measures.filter(timestamp__date__lte=end)

    return render(request, "humidity_history.html", {"measures": measures})


def alerts(request):
    return render(request, "alerts.html")

def tickets(request):
    return render(request, "tickets.html")

def audit_log(request):
    return render(request, "audit.html")

def temperature_history(request):

    start = request.GET.get("start")
    end = request.GET.get("end")

    measures = Measure.objects.all().order_by("timestamp")

    if start:
        measures = measures.filter(timestamp__date__gte=start)
    if end:
        measures = measures.filter(timestamp__date__lte=end)

    return render(request, "temperature_history.html", {"measures": measures})
def export_csv(request):
    sensor = request.GET.get("sensor", None)
    start = request.GET.get("start", None)
    end = request.GET.get("end", None)

    queryset = Measure.objects.all()

    if sensor:
        queryset = queryset.filter(sensor_id=sensor)
    if start:
        queryset = queryset.filter(timestamp__date__gte=start)
    if end:
        queryset = queryset.filter(timestamp__date__lte=end)

    queryset = queryset.order_by("timestamp")

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="coldchain_data.csv"'

    writer = csv.writer(response)
    writer.writerow(["timestamp", "temperature", "humidity", "sensor_id"])

    for m in queryset:
        writer.writerow([m.timestamp, m.temperature, m.humidity, m.sensor_id])

    return response