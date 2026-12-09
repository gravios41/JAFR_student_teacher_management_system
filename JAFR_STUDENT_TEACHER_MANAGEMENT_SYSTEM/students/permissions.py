def get_user_role(user) -> str:
    """Return a display label for the authenticated user's portal role."""
    if not getattr(user, 'is_authenticated', False):
        return ''
    if user.is_superuser or user.is_staff:
        return 'Admin'
    if user.groups.filter(name='Teacher').exists():
        return 'Teacher'
    if user.groups.filter(name='Student').exists():
        return 'Student'
    return 'Staff'


def can_manage_students(user) -> bool:
    """Return True if the user can create, edit, or delete student records."""
    if not getattr(user, 'is_authenticated', False):
        return False
    return (
        user.is_superuser
        or user.is_staff
        or user.groups.filter(name='Teacher').exists()
    )


def can_manage_teachers(user) -> bool:
    """Return True if the user can create, edit, or delete teacher records."""
    if not getattr(user, 'is_authenticated', False):
        return False
    return user.is_superuser or user.is_staff
