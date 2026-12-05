# === Stage 56: Роли доступа ===
# Project: TheaterProps
import functools


def role_check(func):
    def wrapper(self, other, *args, **kwargs):
        if not self._has_role(other):
            raise PermissionError(
                f"User '{other}' is not allowed to perform this action"
            )
        return func(self, other, *args, **kwargs)

    return wrapper


class Role:
    """A simple role with a set of permissions."""

    def __init__(self, name, permissions):
        self.name = name
        self.permissions = set(permissions)

    def has_permission(self, permission):
        return permission in self.permissions


class Reader(Role):
    """Read-only role. Can view data but cannot modify it."""

    def __init__(self, name="reader"):
        super().__init__(name, {"view"})


class Editor(Role):
    """Editor role. Can view and modify data."""

    def __init__(self, name="editor"):
        super().__init__(name, {"view", "edit"})


def build_role(role_name):
    """Return a Role instance based on its name."""
    roles = {
        "reader": Reader,
        "editor": Editor,
    }
    if role_name not in roles:
        raise ValueError(f"Unknown role: {role_name}")
    return roles[role_name]()


def check_permission(user_role, required_permission):
    """Return True if the user role has the required permission."""
    if isinstance(user_role, Reader):
        return required_permission in user_role.permissions
    elif isinstance(user_role, Editor):
        return required_permission in user_role.permissions
    return False


class PropsManager:
    """Manages theater props with role-based access control."""

    def __init__(self, user_role=None):
        self.user_role = user_role or Reader()

    def _has_role(self, role_name):
        return self.user_role.has_permission(
            {"view", "edit"}
        )

    @role_check
    def view(self, prop):
        return prop

    @role_check
    def edit(self, prop, **kwargs):
        if not check_permission(
            self.user_role, "edit"
        ):
            raise PermissionError("Cannot edit without editor role")
        for key, value in kwargs.items():
            if hasattr(prop, key):
                setattr(prop, key, value)
        return prop

    @role_check
    def add(self, prop):
        if not check_permission(
            self.user_role, "edit"
        ):
            raise PermissionError("Cannot add without editor role")
        return prop

    @role_check
    def remove(self, prop):
        if not check_permission(
            self.user_role, "edit"
        ):
            raise PermissionError("Cannot remove without editor role")
        return None
