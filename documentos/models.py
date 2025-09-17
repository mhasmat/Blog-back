from django.db import models

class Documento(models.Model):
  titulo = models.CharField(max_length=100)
  archivo = models.FileField(upload_to="documentos/")
  imagen = models.ImageField(upload_to="imagenes/", null=True, blank=True)

  def __str__(self):
    return self.titulo