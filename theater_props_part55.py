# === Stage 55: Профили пользователей ===
# Project: TheaterProps
from datetime import datetime


class UserProfile:
    def __init__(self, profile_id, name, role="user"):
        self.profile_id = profile_id
        self.name = name
        self.role = role
        self.active = False

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def is_active(self):
        return self.active

    def __repr__(self):
        return f"UserProfile(id={self.profile_id!r}, name={self.name!r}, role={self.role!r}, active={self.active})"


class ProfileManager:
    def __init__(self):
        self.profiles = {}
        self.active_id = None

    def add_profile(self, profile):
        self.profiles[profile.profile_id] = profile

    def set_active(self, profile_id):
        if profile_id in self.profiles:
            for profile in self.profiles.values():
                profile.deactivate()
            target = self.profiles[profile_id]
            target.activate()
            self.active_id = profile_id
            return True
        return False

    def get_active_profile(self):
        if self.active_id is not None:
            return self.profiles.get(self.active_id)
        return None

    def list_profiles(self):
        return list(self.profiles.values())

    def __repr__(self):
        return (
            f"ProfileManager(profiles={list(self.profiles.keys())}, "
            f"active_id={self.active_id!r})"
        )


def create_default_profiles():
    manager = ProfileManager()
    manager.add_profile(UserProfile("admin", "Директор театра", role="admin"))
    manager.add_profile(UserProfile("staff", "Оператор склада", role="staff"))
    manager.add_profile(UserProfile("user", "Пользователь", role="user"))
    manager.set_active("user")
    return manager


if __name__ == "__main__":
    manager = create_default_profiles()
    print(manager.list_profiles())
    print("Active profile:", manager.get_active_profile())
    manager.set_active("admin")
    print("Active profile:", manager.get_active_profile())
