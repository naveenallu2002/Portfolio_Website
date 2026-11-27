from django.contrib import admin
from .models import Destination, Trip

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "budget_per_day")
    search_fields = ("name", "country")

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ("user", "destination", "start_date", "end_date")
