from turtle import update
from venv import create
from django.db import models

class Chat(models.Model):
    title = models.CharField(max_length=100, null=False, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Чат'
        verbose_name_plural = 'Чаты'
        db_table = 'chats'