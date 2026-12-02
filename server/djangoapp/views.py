
from django.http import JsonResponse
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import logout
from .models import CarMake, CarModel
import logging
import json

logger = logging.getLogger(__name__)


# LOGIN
@csrf_exempt
def login_user(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST method required'}, status=405)

    try:
        data = json.loads(request.body)
        username = data.get('userName')
        password = data.get('password')

        if not username or not password:
            return JsonResponse({'error': 'Username and password required'}, status=400)

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return JsonResponse({
                'userName': username,
                'status': 'Authenticated'
            })

        return JsonResponse({'userName': username})

    except (json.JSONDecodeError, ValueError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)


# REGISTRATION
@csrf_exempt
def register_user(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST method required'}, status=405)

    try:
        data = json.loads(request.body)

        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return JsonResponse({
                'error': 'Username and password are required'
            }, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({
                'error': 'Username already exists'
            }, status=400)

        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            email=data.get('email', '')
        )

        return JsonResponse({
            'message': 'Registration successful',
            'userName': user.username
        }, status=201)

    except (json.JSONDecodeError, ValueError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
@csrf_exempt
def logout_request(request):
    if request.method != 'GET':
        return JsonResponse({'error': 'GET method required'}, status=405)
    logout(request)
    return JsonResponse({"userName": ""})
def get_cars(request):
    car_models = CarModel.objects.select_related('car_make').all()

    car_models_list = []

    for car in car_models:
        car_models_list.append({
            "CarModel": {
                "id": car.id,
                "name": car.name,
                "type": car.type,
                "year": car.year,
                "mileage": car.mileage,
                "dealer_id": car.dealer_id
            },
            "CarMake": {
                "id": car.car_make.id,
                "name": car.car_make.name,
                "description": car.car_make.description
            }
        })

    return JsonResponse({"CarModels": car_models_list})