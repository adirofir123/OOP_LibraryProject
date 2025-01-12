from abc import abstractmethod, ABC


class PermissionStrategy(ABC):
    @abstractmethod
    def has_permission(self, user, action):
        pass

class AdminPermissionStrategy(PermissionStrategy):
    def has_permission(self, user, action):
        return 'manage_books' in user.permissions

class UserPermissionStrategy(PermissionStrategy):
    def has_permission(self, user, action):
        return action in user.permissions
