from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .gemini import generate_text
from .models import ChatHistory
from .image_ai import generate_image


class ChatbotView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        message = request.data.get("message")
        mode = request.data.get("mode")

        if mode == "text":

            response = generate_text(message)

        elif mode == "image":

            response = f"https://image.pollinations.ai/prompt/{message}"

        else:

            return Response({"error": "Invalid mode"})

        ChatHistory.objects.create(
            user=request.user,
            message=message,
            response=response,
            mode=mode
        )

        return Response({
            "message": message,
            "response": response,
            "mode": mode
        })


class ChatHistoryView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        chats = ChatHistory.objects.filter(user=request.user)

        data = []

        for chat in chats:

            data.append({
                "message": chat.message,
                "response": chat.response,
                "mode": chat.mode,
                "time": chat.created_at
            })

        return Response(data)