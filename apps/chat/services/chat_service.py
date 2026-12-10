
from apps.chat.services.llm_service import LLMService
from apps.chat.repositories.chat_repository import ChatRepository
from apps.chat.models import Message

from apps.core.exceptions import (
    ConversationNotFoundException,
    AIServiceException,
)


class ChatService:

    def __init__(self):
        self.llm_service = LLMService()
        self.repository = ChatRepository()

    def send_message(self, conversation_id, user_message):

        try:
            conversation = self.repository.get_active_conversation(
                conversation_id
            )
        except Exception as exc:
            from apps.chat.models import Conversation
            if isinstance(exc, Conversation.DoesNotExist):
                raise ConversationNotFoundException(
                    "Conversation not found"
                ) from exc
            raise

        self.repository.create_message(
            conversation=conversation,
            role=Message.Role.USER,
            content=user_message
        )

        history = self.repository.get_conversation_history(
            conversation
        )

        messages = [
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }
        ]

        for message in history:
            messages.append({
                "role": message.role,
                "content": message.content
            })

        try:
            ai_response = self.llm_service.generate_response(messages)
        except Exception as exc:
            raise AIServiceException(
                "Unable to generate AI response"
            ) from exc

        self.repository.create_message(
            conversation=conversation,
            role=Message.Role.ASSISTANT,
            content=ai_response
        )

        return {
            "conversation_id": str(conversation.id),
            "user_message": user_message,
            "assistant_response": ai_response
        }
