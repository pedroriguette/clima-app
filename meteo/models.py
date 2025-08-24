from django.db import models

class WorldCity(models.Model):
    city = models.TextField(blank=True, null=True)
    city_ascii = models.CharField(max_length=100, blank=True, null=True)
    lat = models.FloatField(blank=True, null=True)
    lng = models.FloatField(blank=True, null=True)
    country = models.TextField(blank=True, null=True)
    iso2 = models.CharField(max_length=2, blank=True, null=True)
    iso3 = models.CharField(max_length=3, blank=True, null=True)
    admin_name = models.CharField(max_length=100, blank=True, null=True)
    capital = models.CharField(max_length=50, blank=True, null=True)
    population = models.BigIntegerField(blank=True, null=True)
    id = models.BigIntegerField(primary_key=True, unique=True)

    class Meta:
        db_table = 'worldcities'
