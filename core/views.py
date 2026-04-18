from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User, Role, AccessRule, BusinessResource
from .auth_utils import generate_access_token
from .permissions import RBACPermission


class RegisterView(APIView):
    def post(self, request):
        data = request.data
        if data.get('password') != data.get('repeat_password'):
            return Response({'error': 'Passwords do not match'}, status=400)
        
        role, _ = Role.objects.get_or_create(name='User')
        
        if User.objects.filter(email=data['email']).exists():
             return Response({'error': 'Email exists'}, status=400)

        user = User(
            email=data['email'],
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            role=role
        )
        user.set_password(data['password'])
        user.save()
        
        return Response({'message': 'User created'}, status=201)

class LoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'error': 'Invalid credentials'}, status=401)
            
        if not user.check_password(password):
            return Response({'error': 'Invalid credentials'}, status=401)
            
        if not user.is_active:
            return Response({'error': 'Account deleted'}, status=403)
            
        token = generate_access_token(user)
        return Response({'token': token})

class LogoutView(APIView):
    def post(self, request):
        return Response({'message': 'Logged out'})

class UserProfileView(APIView):
    def delete(self, request):
        # Мягкое удаление
        if not getattr(request, 'custom_user', None):
            return Response(status=401)
        u = request.custom_user
        u.is_active = False
        u.save()
        return Response({'message': 'Account deleted (soft)'})

# Mock Business Data

class MockOrder:
    def __init__(self, id, desc, owner_id):
        self.id = id
        self.description = desc
        self.owner_id = owner_id

# Имитация БД:
MOCK_DB = [
    MockOrder(1, "Super Secret Order", 999), 
    MockOrder(2, "My User Order", 0), # ID владельца
]

class OrderListView(APIView):
    permission_classes = [RBACPermission]
    resource_code = 'orders'

    def get(self, request):
        user = request.custom_user
        rule = AccessRule.objects.get(role=user.role, resource__code=self.resource_code)
        
        results = []
        for order in MOCK_DB:
            owner = user.id if order.owner_id == 0 else order.owner_id
            
            if rule.can_read_all:
                results.append(order)
            elif rule.can_read_own and owner == user.id:
                results.append(order)
        
        data = [{'id': o.id, 'desc': o.description, 'owner_id': o.owner_id} for o in results]
        return Response(data)
