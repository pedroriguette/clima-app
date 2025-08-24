from datetime import datetime
from django.http import HttpResponse
from django.template import loader
from meteo.models import WorldCity
import requests
import geocoder


def temp_here(request):
    location = geocoder.ip('me').latlng
    temp = get_temp(location)
    template = loader.get_template('index.html')
    context = {
        'city': 'Your location',
        'temp': temp
        }
    return HttpResponse(template.render(context, request))


def get_temp(location):
    endpoint = "https://api.open-meteo.com/v1/forecast"
    api_requests = f"{endpoint}?latitude={location[0]}&longitude={location[1]}&hourly=temperature_2m"
    now = datetime.now()
    hour = now.hour
    meteo_data = requests.get(api_requests).json()
    temp = meteo_data['hourly']['temperature_2m'][hour]
    return temp


def temp_somewhere(request):
    random_item = WorldCity.objects.all().order_by('?').first()
    city = random_item.city
    country = random_item.country
    location = [random_item.lat, random_item.lng]
    temp = get_temp(location)
    template = loader.get_template('index.html')
    context = {
        'city': city,
        'temp': temp,
        'country': country,
    }
    return HttpResponse(template.render(context, request))

