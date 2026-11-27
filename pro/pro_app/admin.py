from django.contrib import admin
from .models import *

admin.site.register(User)
admin.site.register(Transport)
admin.site.register(Request)
admin.site.register(Review)