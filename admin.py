from django.contrib import admin

from myapp.models import sendmessage


# Register your models here.

class showsendmessage(admin.ModelAdmin):
    list_display = ['messager_name','email','subject','message']

admin.site.register(sendmessage,showsendmessage)