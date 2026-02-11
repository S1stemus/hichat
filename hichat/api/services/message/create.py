from service_objects.services import ServiceWithResult
from django import forms
from models.models import Message, Chat
from service_objects.errors import NotFound

class MessageCreateService(ServiceWithResult):
    text = forms.CharField(max_length=2000, required=True)
    chat_id = forms.IntegerField(required=True, min_value=1)

    custom_validations = ['_validate_chat_id']
    def process(self):
        self.run_custom_validations()
        if self.is_valid():
            self.result = self._create_message
        return self
       
    @property
    def _create_message(self):
        message = Message.objects.create(text=self.cleaned_data['text'], chat_id=self.cleaned_data['chat_id'])
        return message
    
    def _validate_chat_id(self):
        if not Chat.objects.filter(id=self.cleaned_data['chat_id']).exists():
            self.add_error("current_user", NotFound(message="неправильный id чата"))