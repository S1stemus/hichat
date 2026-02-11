from service_objects.services import ServiceWithResult
from django import forms
from models.models import Chat

class ChatCreateService(ServiceWithResult):
    title = forms.CharField(max_length=100, required=True)

    def process(self):
        self.result = self.create_chat
        return self
    
    @property
    def create_chat(self):
        chat = Chat.objects.create(title=self.cleaned_data['title'])
        return chat
    