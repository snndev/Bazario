# myadmin/admin.py
from django.contrib import admin

class MyAdminSite(admin.AdminSite):
    def has_permission(self, request):
        # faqat superuser kirishi uchun
        return request.user.is_active and request.user.is_superuser

admin_site = MyAdminSite(name="admin")

