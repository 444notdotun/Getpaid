from django.conf import settings
from django.db import models
from django.conf import settings

class Notification(models.Model):
    CHANNEL_TYPES = (
    ('EMAIL', 'Email'),
    ('SMS', 'SMS'),
    )
    wallet = models.CharField(max_length=10,blank=True,null=True)
    reference = models.CharField(max_length=10, unique=True, blank=True,null=True)
    message = models.TextField()
    channel=models.CharField(max_length=40, choices=CHANNEL_TYPES, blank=True,default='EMAIL')
    event_type = models.CharField(max_length=30)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)