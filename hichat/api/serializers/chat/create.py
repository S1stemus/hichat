from models.models import Chat
from rest_framework import serializers


class ChatCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chat
        fields = ['title']