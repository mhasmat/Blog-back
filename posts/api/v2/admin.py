from django.contrib import admin
from .models import Post, Categoria, Comentario

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
  list_display = ('titulo', 'autor', 'publicado', 'fecha_creacion')
  list_filter = ('publicado', 'fecha_creacion', 'categoria')
  search_fields = ('titulo', 'contenido')

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
  list_display = ('nombre',)
  search_fields = ('nombre',)

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
  list_display = ('post', 'autor', 'fecha')
  list_filter = ('fecha',)
  search_fields = ('autor', 'texto')
