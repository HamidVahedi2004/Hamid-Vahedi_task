from django.db import models

# Create your models here.
class Message(models.Model):
    STATUS_CHOICES= [
        ('sent', 'sent'),
        ('pending', 'pending'),
        ('failed', 'failed'),
    ]
    text= models.TextField()
    created_at= models.DateTimeField(auto_now_add=True)
    status= models.CharField(choices=STATUS_CHOICES, default='pending')
    
    def __str__(self):
        return self.text