import jwt
import datetime
from django.conf import settings
from rest_framework import exceptions
from .models import User

ALGORITHM = 'HS256'

def generate_access_token(user):
    payload = {
        'user_id': user.id,
        'role': user.role.name if user.role else None,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1),
        'iat': datetime.datetime.utcnow()
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=ALGORITHM)

def get_user_from_token(token):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        user = User.objects.get(id=payload['user_id'])
        if not user.is_active:
            raise exceptions.AuthenticationFailed('User is inactive')
        return user
    except jwt.ExpiredSignatureError:
        raise exceptions.AuthenticationFailed('Token expired')
    except (jwt.InvalidTokenError, User.DoesNotExist):
        raise exceptions.AuthenticationFailed('Invalid token')
