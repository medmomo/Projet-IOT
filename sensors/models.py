from django.db import models

class Measure(models.Model):
    sensor_id = models.IntegerField()
    temperature = models.FloatField()
    humidity = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sensor {self.sensor_id} - {self.temperature}°C / {self.humidity}%"
