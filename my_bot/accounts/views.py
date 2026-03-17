from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import get_user_model , authenticate
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()   # IMPORTANT ()

class SignupView(APIView):

    def post(self, request):

        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return Response({"message": "User created successfully"})
    
class Loginview (APIView):

        def post(self,request):

            username= request.data.get("username")
            password=request.data.get("password")
            user = authenticate(username=username, password=password)

            if user is None :
                return Response({"error": "Invalid credentials"}, status=401)
            
            refresh= RefreshToken.for_user(user)

            return Response({
            "message": "Login successful",
            "refresh": str(refresh),
            "access": str(refresh.access_token)
        })