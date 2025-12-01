from rest_framework import permissions
from .models import AccessRule

class RBACPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        # 1. Проверяем аутентификацию
        if not getattr(request, 'custom_user', None):
            return False
            
        user = request.custom_user
        if not user.role:
            return False

        # 2. Определяем ресурс
        resource_code = getattr(view, 'resource_code', None)
        if not resource_code:
            return True

        # 3. Ищем правила в БД
        try:
            rule = AccessRule.objects.get(role=user.role, resource__code=resource_code)
        except AccessRule.DoesNotExist:
            return False

        # 4. Проверяем метод
        if request.method == 'POST':
            return rule.can_create
        if request.method == 'GET':
            return rule.can_read_own or rule.can_read_all
        if request.method in ['PUT', 'PATCH']:
            return rule.can_update_own or rule.can_update_all
        if request.method == 'DELETE':
            return rule.can_delete_own or rule.can_delete_all
            
        return False

    def has_object_permission(self, request, view, obj):
        user = request.custom_user
        rule = AccessRule.objects.get(role=user.role, resource__code=view.resource_code)
        
        # Предполагаем, что у объекта есть поле owner_id
        is_owner = getattr(obj, 'owner_id', None) == user.id

        if request.method == 'GET':
            return rule.can_read_all or (rule.can_read_own and is_owner)
        if request.method in ['PUT', 'PATCH']:
            return rule.can_update_all or (rule.can_update_own and is_owner)
        if request.method == 'DELETE':
            return rule.can_delete_all or (rule.can_delete_own and is_owner)

        return False
