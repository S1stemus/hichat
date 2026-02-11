from service_objects.services import ServiceWithResult
from django import forms
from models.models import Chat, Message
from service_objects.errors import NotFound
from django.db.models import Prefetch


class ChatShowService(ServiceWithResult):
    chat_id = forms.IntegerField(required=True, min_value=1)
    limit = forms.IntegerField(required=True, max_value=100)
    custom_validations = ['_validate_chat_id']

    def process(self):
        self.run_custom_validations()
        if self.is_valid():
            self.result = self._show_chat
        return self
       
    @property
    def _show_chat(self):

        try:
            print(self.cleaned_data['limit'])
             
            messages = Message.objects.filter(chat_id=self.cleaned_data['chat_id']).order_by('-created_at')[:2]
            messages = messages[:self.cleaned_data['limit']]
            print(messages[:self.cleaned_data['limit']])
            chat = (
                Chat.objects.filter(id=self.cleaned_data['chat_id'])
                .prefetch_related(
                    Prefetch('messages', queryset= messages, to_attr='limited_messages')
                )   
                    .first()          
                )
            return chat
        except Chat.DoesNotExist:
            return None

    def _validate_chat_id(self):
        if not Chat.objects.filter(id=self.cleaned_data['chat_id']).exists():
            self.add_error("current_user", NotFound(message="неправильный id чата"))