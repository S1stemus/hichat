# hichat
тестовое задание для hightalelnt


# Models
1. ## Message
    ```python
    class Message(models.Model):    
        text = models.TextField(max_length=2000, blank=True, null=True)
        chat = models.ForeignKey('Chat', on_delete=models.CASCADE,             related_name='messages')
        created_at = models.DateTimeField(auto_now_add=True)
        updated_at = models.DateTimeField(auto_now=True)
    ```
1. ## Chat
    ```python
    class Chat(models.Model):
        title = models.CharField(max_length=100, null=False, blank=False)
        created_at = models.DateTimeField(auto_now_add=True)
        updated_at = models.DateTimeField(auto_now=True)

    ```

# API
1. ## Chat
    1. ## GET http://127.0.0.1:8000/api/chat/<int:chat_id>/?limit
        возвращает чат с последними  сообщениями 
    2. ## POST http://127.0.0.1:8000/api/chat/<int:chat_id>/message
        добавляет сообщение в чат
    3. ## DELETE http://127.0.0.1:8000/api/chat/<int:chat_id>
        удаляет чат вместе со всеми комментариями
    4. ## POST http://127.0.0.1:8000/api/chat/
        создает чат


4. ## Swagger
    весь Api задокументирован в  swagge для более удобного тестирования

    ## http://127.0.0.1:8000/api/docs/#/
# Как запустить
1. ## Скачать репозиторий
    
    ```bash
    git clone https://github.com/S1stemus/hichat
    ```
2. ## Перейти в папку репозитория 
    ```bash
    cd hichat
    ```    
3. ## Выполнить команду
    ```bash
     sudo docker compose up
    ``` 