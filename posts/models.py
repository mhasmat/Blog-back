from django.db import models
# from django.contrib.auth.models import User
from django.conf import settings

class Categoria(models.Model):
  nombre = models.CharField(max_length=100)

  def __str__(self):
    return self.nombre

class Post(models.Model):
  titulo = models.CharField(max_length=200)
  contenido = models.TextField()
  # autor = models.CharField(max_length=100, null=True, blank=True)
  autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
  fecha_creacion = models.DateTimeField(auto_now_add=True)
  publicado = models.BooleanField(default=False)
  categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='posts')

  class Meta:
    db_table = 'posts'
    default_related_name = 'posts'

  def __str__(self):    
    return f"{self.titulo.upper()} - by {self.autor}"
  
class Comentario(models.Model):
  post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comentarios')
  autor = models.CharField(max_length=100)
  texto = models.TextField()
  fecha = models.DateTimeField(auto_now_add=True)

  class Meta:
    ordering = ['fecha']

  def __str__(self):
    return f"Comentario de {self.autor} | {self.fecha.date()}"