
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from unittest.mock import patch

from apps.chat.models import Conversation, Message


class ConversationAPITest(TestCase):

    def setUp(self):
        self.client = APIClient()
        self.url = "/api/chat/conversations/"

    def test_create_conversation(self):
        response = self.client.post(self.url)

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )
        self.assertIn("conversation_id", response.data)
        self.assertEqual(Conversation.objects.count(), 1)


class SendMessageAPITest(TestCase):
    def test_send_message_with_invalid_uuid(self):
        response = self.client.post(
        self.url,
        {
            "conversation_id": "invalid-uuid",
            "message": "Hello AI"
        },
        format="json"
    )
        self.assertEqual(
        response.status_code,
        status.HTTP_400_BAD_REQUEST
    )
        self.assertIn("conversation_id", response.data)

    def setUp(self):
        self.client = APIClient()
        self.conversation = Conversation.objects.create(
            title="API Test Conversation"
        )
        self.url = "/api/chat/messages/"

    def test_send_empty_message(self):
        response = self.client.post(
            self.url,
            {
                "conversation_id": str(self.conversation.id),
                "message": ""
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("message", response.data)

    @patch("apps.chat.services.chat_service.LLMService.generate_response")
    def test_ai_service_failure(self, mock_generate_response):
        mock_generate_response.side_effect = Exception(
            "Gemini API unavailable"
        )

        response = self.client.post(
            self.url,
            {
                "conversation_id": str(self.conversation.id),
                "message": "Hello AI"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_502_BAD_GATEWAY
        )
        self.assertEqual(
            response.data["error"],
            "Unable to generate AI response"
        )

    def test_send_message_with_invalid_conversation(self):
        import uuid

        response = self.client.post(
            self.url,
            {
                "conversation_id": str(uuid.uuid4()),
                "message": "Hello AI"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )
        self.assertEqual(
            response.data["error"],
            "Conversation not found"
        )

    @patch("apps.chat.services.chat_service.LLMService.generate_response")
    def test_send_message(self, mock_generate_response):
        mock_generate_response.return_value = "Hello! How can I help you?"

        response = self.client.post(
            self.url,
            {
                "conversation_id": str(self.conversation.id),
                "message": "Hello AI"
            },
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(
            response.data["assistant_response"],
            "Hello! How can I help you?"
        )
        self.assertEqual(Message.objects.count(), 2)
        mock_generate_response.assert_called_once()
