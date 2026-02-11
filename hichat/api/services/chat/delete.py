from service_objects.services import ServiceWithResult
from django import forms
from models.models import Chat
from service_objects.errors import NotFound

class ChatDeleteService(ServiceWithResult):
    chat_id = forms.IntegerField(required=True, min_value=1)
    custom_validations = ['_validate_chat_id']

    def process(self):
        self.run_custom_validations()
        if self.is_valid():
            self.result = self._delete
        return self

    
    @property
    def _delete(self):
        chat = Chat.objects.filter(id=self.cleaned_data['chat_id'])
        chat.delete()
        return self
    def _validate_chat_id(self):
        if not Chat.objects.filter(id=self.cleaned_data['chat_id']).exists():
            self.add_error("current_user", NotFound(message="неправильный id чата"))