
from django.contrib import admin
from .models import AccountBalance

admin.site.register(AccountBalance)

admin.site.site_title = 'Wallet Admin'
admin.site.index_title = 'Wallet Administration'
admin.site.site_header = 'Wallet Admin Portal'

admin.site.login_template = 'admin/login.html'
admin.site.logout_template = 'admin/logout.html'
