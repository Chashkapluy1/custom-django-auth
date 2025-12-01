from django.utils.deprecation import MiddlewareMixin
from .auth_utils import get_user_from_token


class JWTAuthMiddleware(MiddlewareMixin):
    def process_request(self, request):
        auth_header = request.headers.get('Authorization')
        request.custom_user = None

        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]
            try:
                user = get_user_from_token(token)
                request.custom_user = user
            except Exception:
                pass
