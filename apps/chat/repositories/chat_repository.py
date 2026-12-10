
from apps.chat.models import Conversation, Message


class ChatRepository:

    @staticmethod
    def get_active_conversation(conversation_id):
        return Conversation.objects.get(
            id=conversation_id,
            is_active=True
        )

    @staticmethod
    def create_message(conversation, role, content):
        return Message.objects.create(
            conversation=conversation,
            role=role,
            content=content
        )

    @staticmethod
    def get_conversation_history(conversation):
        return conversation.messages.order_by("created_at")

    @staticmethod
    def get_conversation_by_id(conversation_id):
        return Conversation.objects.get(id=conversation_id)
