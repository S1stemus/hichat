from models.models import Message
from rest_framework import serializers

class MessageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['text', 'chat_id']