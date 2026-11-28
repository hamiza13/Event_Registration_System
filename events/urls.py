
from django.urls import path
from . import views

urlpatterns = [
    path('events/', views.event_list, name='event_list'),

    path('events/create/', views.create_event, name='create_event'),

    path('events/<int:event_id>/', views.event_detail, name='event_detail'),

    path('events/<int:event_id>/register/', views.register_event, name='register_event'),

    path('events/<int:event_id>/registrations/', views.event_registrations, name='event_registrations'),

    path('registrations/<int:registration_id>/cancel/',views.cancel_registration,name='cancel_registration'),
]
