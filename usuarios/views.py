from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate ,get_user_model
from google.oauth2 import id_token
from google.auth.transport import requests as google_requests
from django.conf import settings
from .serializers import UserRegistrationSerializer, UserSerializer

User = get_user_model()

class UserRegistrationView(APIView):
  permission_classes = [AllowAny]

  def post(self, request):
    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():
      user = serializer.save()
      refresh = RefreshToken.for_user(user)

      return Response({
        "user": UserSerializer(user).data,
        "refresh": str(refresh),
        "access": str(refresh.access_token),
        "message": "Usuario creado exitosamente!"
      }, status=status.HTTP_201_CREATED) 
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
  
class UserLoginView(APIView):
  permission_classes = [AllowAny]

  def post(self, request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user:
      refresh = RefreshToken.for_user(user)
      return Response({
        "user": UserSerializer(user).data,
        "refresh": str(refresh),
        "access": str(refresh.access_token)
      })
    
    return Response(
      {"error": "Credenciales inválidas"},
      status=status.HTTP_401_UNAUTHORIZED
    )

class UserProfileView(APIView):
  permission_classes = [IsAuthenticated]

  def get(self, request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)

class GoogleLoginView(APIView):
  permission_classes = [AllowAny]

  def post(self, request):
    token = request.data.get("id_token")

    if not token:
      return Response({"error": "Token requerido"}, status=status.HTTP_400_BAD_REQUEST)

    try:      
      # Verifica el token con Google
      id_info = id_token.verify_oauth2_token(
        token,
        google_requests.Request(),  
        settings.GOOGLE_CLIENT_ID
      )

      # verifica audiencia
      if id_info['aud'] != settings.GOOGLE_CLIENT_ID:
        return Response(
          {"error": "Client ID inválido"}, 
          status=status.HTTP_400_BAD_REQUEST
        )

      email = id_info.get("email")
      first_name = id_info.get("given_name", "")
      last_name = id_info.get("family_name", "")

      # Buscar o crear usuario
      try:
        user = User.objects.get(email=email)
      except User.DoesNotExist:
        # Crear username único
        base_username = email.split("@")[0]
        username = base_username
        counter = 1
        while User.objects.filter(username=username).exists():
          username = f"{base_username}{counter}"
          counter += 1
                
        user = User.objects.create_user(
          username=username,
          email=email,
          first_name=first_name,
          last_name=last_name
        )

      # Generar tokens JWT
      refresh = RefreshToken.for_user(user)
      return Response({
        "refresh": str(refresh),
        "access": str(refresh.access_token),
        "user": UserSerializer(user).data
      })

    except ValueError as e:
      return Response(
        {"error": "Token inválido", "details": str(e)}, status=status.HTTP_400_BAD_REQUEST
      )