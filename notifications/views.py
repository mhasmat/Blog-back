from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from .tasks import send_welcome_email

class SendTestEmailView(APIView):
  def post(self, request):
    email = request.data.get("email")
    name = request.data.get("name")
    subject = "Bienvenido a Cerebro Backend"
    message = f"Hola {name}, ¡gracias por unirte!"

    transaction.on_commit(lambda: send_welcome_email.delay(subject, message, email))
    
    return Response({"detail": "Email encolado"}, status=status.HTTP_202_ACCEPTED)



