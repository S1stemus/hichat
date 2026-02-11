from models.models import Chat
from rest_framework import serializers
from api.serializers.messages.show import MessageShowSerializer

class ChatShowSerializer(serializers.ModelSerializer):

    chat_messages = MessageShowSerializer(source='limited_messages',many=True)

    class Meta:
        model = Chat
        fields = ['id','title','chat_messages', 'created_at','updated_at']