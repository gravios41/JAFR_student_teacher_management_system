from .permissions import can_manage_students, can_manage_teachers, get_user_role


def portal_permissions(request):
    """Expose role label and directory management permissions to all templates."""
    user = getattr(request, 'user', None)
    return {
        'user_role': get_user_role(user),
        'can_manage_students': can_manage_students(user),
        'can_manage_teachers': can_manage_teachers(user),
    }
