from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_welcome_email(subject: str, message: str, recipient: str):
  send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [recipient])
  return f"Email enviado a {recipient}"
