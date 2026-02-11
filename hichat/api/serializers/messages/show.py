from models.models import Message
from rest_framework import serializers

class MessageShowSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ['id', 'text', 'chat_id']