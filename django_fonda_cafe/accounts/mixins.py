from django.contrib.auth.mixins import UserPassesTestMixin
class OwnerOrStaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        user = self.request.user
        owner = getattr(obj, "user", None)
        return user.is_staff or (owner and owner == user)
