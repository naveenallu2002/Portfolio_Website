from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("destination/<int:pk>/", views.destination_detail, name="destination_detail"),
    path("signup/", views.signup, name="signup"),
    path("trips/", views.TripListView.as_view(), name="trip_list"),
    path("trips/add/", views.TripCreateView.as_view(), name="trip_create"),
    path("trips/<int:pk>/edit/", views.TripUpdateView.as_view(), name="trip_update"),
    path("trips/<int:pk>/delete/", views.TripDeleteView.as_view(), name="trip_delete"),
]
