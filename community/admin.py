from django.contrib import admin

from .models import Advisor, Booking, Group, Member, Thread

admin.site.register(Member)
admin.site.register(Group)
admin.site.register(Thread)
admin.site.register(Advisor)
admin.site.register(Booking)
