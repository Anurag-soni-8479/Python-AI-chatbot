
class ChatbotException(Exception):
    """Base exception for chatbot application."""
    pass


class ConversationNotFoundException(ChatbotException):
    """Raised when conversation does not exist."""
    pass


class AIServiceException(ChatbotException):
    """Raised when AI service fails."""
    pass
