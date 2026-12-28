from rest_framework.permissions import BasePermission

class IsAdministrator(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and (
                request.user.role == 'administrator'
                or request.user.is_superuser
            )
        )

class IsStaffOrAdministrator(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and  (
                request.user.role in ['staff', 'administrator']
                or request.user.is_superuser
            )
        )

class IsCustomerOrAbove(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in [
                'customer',
                'staff',
                'administrator'
            ]
        )