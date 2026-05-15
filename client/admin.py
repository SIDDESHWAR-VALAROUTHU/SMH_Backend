from django.contrib import admin
from .models import (
    Client,
    SMH,
    Platform,
    ClientPlatform,
    SocialMediaAccount,
    Package,
    ClientSubscription,
    Post,
    PostPlatform,
    PostApproval,
    PostSchedule,
    Report,
    Notification
)




admin.site.register(Client)
admin.site.register(SMH)
admin.site.register(Platform)
admin.site.register(ClientPlatform)
admin.site.register(SocialMediaAccount)
admin.site.register(Package)
admin.site.register(ClientSubscription)
admin.site.register(Post)
admin.site.register(PostPlatform)
admin.site.register(PostApproval)
admin.site.register(PostSchedule)
admin.site.register(Report)
admin.site.register(Notification)