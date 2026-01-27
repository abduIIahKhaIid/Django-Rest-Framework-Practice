from rest_framework import generics
from .serializers import RegistrationSerializer
from rest_framework.permissions import AllowAny
from rest_framework.decorators import api_view
from rest_framework.response import Response

class RegistrationGV(generics.CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [AllowAny]
    
@api_view(['POST',])
def logout_view(request):
    request.user.auth_token.delete()
    return Response(status=204)