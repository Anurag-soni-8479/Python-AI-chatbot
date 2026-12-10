
import logging

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from apps.chat.serializers import ChatRequestSerializer
from apps.chat.services.chat_service import ChatService
from apps.chat.models import Conversation
from apps.core.exceptions import (
    ConversationNotFoundException,
    AIServiceException,
)

logger = logging.getLogger(__name__)


@api_view(["POST"])
def create_conversation(request):
    conversation = Conversation.objects.create()

    return Response(
        {
            "conversation_id": str(conversation.id),
            "message": "Conversation created successfully",
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(["POST"])
def send_chat_message(request):
    serializer = ChatRequestSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    try:
        service = ChatService()

        result = service.send_message(
            conversation_id=serializer.validated_data["conversation_id"],
            user_message=serializer.validated_data["message"],
        )

        return Response(result, status=status.HTTP_200_OK)

    except ConversationNotFoundException as exc:
        return Response(
            {"error": str(exc)},
            status=status.HTTP_404_NOT_FOUND,
        )

    except AIServiceException as exc:
        logger.exception("AI service failed")
        return Response(
            {"error": str(exc)},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    except Exception:
        logger.exception("Unexpected chat error")
        return Response(
            {"error": "Unexpected server error"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
