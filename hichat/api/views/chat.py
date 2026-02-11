from rest_framework.views import APIView
from rest_framework.response import Response
from service_objects.services import ServiceOutcome
from api.serializers.chat.create import ChatCreateSerializer
from api.serializers.chat.show import ChatShowSerializer
from api.serializers.messages.create import MessageCreateSerializer
from api.serializers.messages.show import MessageShowSerializer 
from api.services.chat.create import ChatCreateService
from api.services.message.create import MessageCreateService
from api.services.chat.show import ChatShowService
from api.services.chat.delete import ChatDeleteService
from rest_framework import status
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema


class ChatCreateView(APIView):
    @extend_schema(
        tags=["Чат"],
        summary="Создание чата",
        description="Создание чата",
        responses={201: ChatCreateSerializer},
        request=ChatCreateSerializer,
    )
    def post(self, request, *args, **kwargs):
        outcome = ServiceOutcome(ChatCreateService, request.data)
        return Response(ChatShowSerializer(outcome.result).data,status=status.HTTP_201_CREATED)
class ChatMessageView(APIView):
    @extend_schema(
        tags=["Чат"],
        summary="Сообщение в чат",
        description="Сообщение в чат",
        responses={200: MessageShowSerializer},
        request=MessageCreateSerializer,
    )
    def post(self, request, *args, **kwargs):
        outcome = ServiceOutcome(MessageCreateService, request.data|{'chat_id': kwargs['chat_id']})
        return Response(MessageShowSerializer(outcome.result).data, status=status.HTTP_201_CREATED)
    
class ChatRetrieveDeleteView(APIView):
    @extend_schema(
        tags=["Чат"],
        summary="Показать чат с последними  n  сообщений",
        description="Показать чат",
        responses={200: ChatShowSerializer},
        parameters=[
            OpenApiParameter('limit', OpenApiTypes.INT, OpenApiParameter.QUERY, required=False, default=20),
        ]
    )
    def get(self, request, *args, **kwargs):
        limit = int(request.query_params.get('limit', 20))
        limit = min(limit, 100)
        outcome = ServiceOutcome(ChatShowService, {'chat_id': kwargs['chat_id'], 'limit': limit})
        return Response(ChatShowSerializer(outcome.result).data,status=status.HTTP_200_OK)
    
    @extend_schema(
        tags=["Чат"],
        summary="Удаление чата",
        description="Удаление чата",
    )
    def delete(self, request, *args, **kwargs):
        outcome = ServiceOutcome(ChatDeleteService, {'chat_id': kwargs['chat_id']})
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    

