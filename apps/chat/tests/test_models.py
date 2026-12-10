
from django.test import TestCase

from apps.chat.models import Conversation


class ConversationModelTest(TestCase):

    def test_conversation_creation(self):
        conversation = Conversation.objects.create(
            title="Test Conversation"
        )

        self.assertIsNotNone(conversation.id)
        self.assertEqual(conversation.title, "Test Conversation")
        self.assertTrue(conversation.is_active)

    def test_conversation_default_title(self):
        conversation = Conversation.objects.create()

        self.assertEqual(conversation.title, "")
        self.assertTrue(conversation.is_active)

from apps.chat.models import Message


class MessageModelTest(TestCase):

    def setUp(self):
        self.conversation = Conversation.objects.create(
            title="Message Test Conversation"
        )

    def test_message_creation(self):
        message = Message.objects.create(
            conversation=self.conversation,
            role=Message.Role.USER,
            content="Hello AI"
        )

        self.assertIsNotNone(message.id)
        self.assertEqual(message.content, "Hello AI")
        self.assertEqual(message.role, Message.Role.USER)
        self.assertEqual(message.conversation, self.conversation)

    def test_message_default_relationship(self):
        message = Message.objects.create(
            conversation=self.conversation,
            role=Message.Role.ASSISTANT,
            content="Hello User"
        )

        self.assertEqual(
            self.conversation.messages.count(),
            1
        )
        self.assertEqual(
            message.role,
            Message.Role.ASSISTANT
        )
