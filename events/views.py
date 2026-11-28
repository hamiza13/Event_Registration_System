from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from .models import Event, Registration
# Create your views here.
def event_list(request):
    events = Event.objects.all()

    data = []

    for event in events:
        data.append({
            'id': event.id,
            'title': event.title,
            'description': event.description,
            'date': event.date,
            'location': event.location,
            'total_seats': event.total_seats
        })

    return JsonResponse(data, safe=False)

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.dateparse import parse_datetime
from .models import Event


@csrf_exempt
def create_event(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST method required"}, status=405)

    try:
        data = json.loads(request.body)

        title = data["title"]
        description = data["description"]
        date = parse_datetime(data["date"])
        location = data["location"]
        total_seats = int(data["total_seats"])

        if not date or total_seats <= 0:
            return JsonResponse({"error": "Invalid date or seat count"}, status=400)

        event = Event.objects.create(
            title=title,
            description=description,
            date=date,
            location=location,
            total_seats=total_seats
        )

        return JsonResponse({
            "message": "Event created successfully!",
            "event_id": event.id,
            "title": event.title
        }, status=201)

    except (KeyError, ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse({"error": "Invalid or missing event data"}, status=400)


def event_detail(request, event_id):
    try:
        event = Event.objects.get(id=event_id)

        data = {
            "id": event.id,
            "title": event.title,
            "description": event.description,
            "date": event.date.isoformat(),
            "location": event.location,
            "total_seats": event.total_seats
        }

        return JsonResponse(data)

    except Event.DoesNotExist:
        return JsonResponse(
            {"error": "Event not found"},
            status=404
        )


@csrf_exempt
def register_event(request, event_id):
    if request.method != "POST":
        return JsonResponse(
            {"error": "POST method required"},
            status=405
        )

    try:
        data = json.loads(request.body)

        name = data["name"]
        email = data["email"]

        event = Event.objects.get(id=event_id)

        if Registration.objects.filter(
            event=event,
            email=email
        ).exists():
            return JsonResponse(
                {"error": "Already registered"},
                status=400
            )

        registered_count = Registration.objects.filter(
            event=event
        ).count()

        if registered_count >= event.total_seats:
            return JsonResponse(
                {"error": "Event is full"},
                status=400
            )

        registration = Registration.objects.create(
            event=event,
            name=name,
            email=email
        )

        return JsonResponse({
            "message": "Registration successful!",
            "registration_id": registration.id,
            "event": event.title,
            "name": name
        }, status=201)

    except Event.DoesNotExist:
        return JsonResponse(
            {"error": "Event not found"},
            status=404
        )

    except (KeyError, ValueError, TypeError, json.JSONDecodeError):
        return JsonResponse(
            {"error": "Invalid registration data"},
            status=400
        )

def event_registrations(request, event_id):
    try:
        event = Event.objects.get(id=event_id)
        registrations = Registration.objects.filter(event=event)

        data = []
        for registration in registrations:
            data.append({
                "id": registration.id,
                "name": registration.name,
                "email": registration.email,
                "registered_at": registration.registered_at.isoformat()
            })

        return JsonResponse({
            "event": event.title,
            "registrations": data
        })

    except Event.DoesNotExist:
        return JsonResponse({"error": "Event not found"}, status=404)   

@csrf_exempt
def cancel_registration(request, registration_id):
    if request.method != "DELETE":
        return JsonResponse(
            {"error": "DELETE method required"},
            status=405
        )

    try:
        registration = Registration.objects.get(id=registration_id)
        registration.delete()

        return JsonResponse({
            "message": "Registration cancelled successfully!"
        })

    except Registration.DoesNotExist:
        return JsonResponse(
            {"error": "Registration not found"},
            status=404
        )