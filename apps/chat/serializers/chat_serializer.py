from rest_framework import serializers


class ChatRequestSerializer(serializers.Serializer):
    conversation_id = serializers.UUIDField()
    message = serializers.CharField(
        required=True,
        allow_blank=False
    )