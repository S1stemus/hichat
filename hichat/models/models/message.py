from django.db import models

class Message(models.Model):    
    text = models.TextField(max_length=2000, blank=True, null=True)
    chat = models.ForeignKey('Chat', on_delete=models.CASCADE, related_name='messages')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        db_table = 'messages'


