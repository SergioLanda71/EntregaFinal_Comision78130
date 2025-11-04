from django.contrib.auth.mixins import UserPassesTestMixin
class OwnerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        obj = self.get_object()
        return obj.user == self.request.user or self.request.user.is_staff
