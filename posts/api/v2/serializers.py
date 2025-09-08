from rest_framework import serializers
from posts.models import Post, Categoria, Comentario
from django.contrib.auth import get_user_model

User = get_user_model()

class CategoriaSerializer(serializers.ModelSerializer):
  categoria_post = serializers.SerializerMethodField()

  class Meta:
    model = Categoria
    fields = ['id', 'nombre', 'categoria_post']

  def get_categoria_post(self, obj):
    return {obj.nombre}


class PostListSerializer(serializers.ModelSerializer):
    """Serializer para listados de posts (sin contenido completo)"""
    autor = serializers.StringRelatedField()
    categoria = serializers.StringRelatedField()
    contenido = serializers.SerializerMethodField()
    
    class Meta:
        model = Post
        fields = ['id', 'titulo', 'contenido', 'autor',  'publicado', 'categoria']
        # 'fecha_creacion',
        ref_name = 'v2_PostListSerializer'
    
    def get_contenido(self, obj):
        return obj.contenido[:150] + "..." if len(obj.contenido) > 150 else obj.contenido

class PostDetailSerializer(serializers.ModelSerializer):
  """Serializer para detalle de post (con contenido completo y comentarios)"""
  autor = serializers.StringRelatedField()
  categoria = CategoriaSerializer(read_only=True)
  categoria_id = serializers.PrimaryKeyRelatedField(
    queryset=Categoria.objects.all(), 
    source='categoria', 
    write_only=True
  )
  comentarios = serializers.SerializerMethodField()
    
  class Meta:
    model = Post
    fields = [
      'id', 'titulo', 'contenido', 'autor',  
      'publicado', 'categoria', 'categoria_id', 'comentarios'
    ]
    # 'fecha_creacion',
  def get_comentarios(self, obj):
    comentarios = obj.comentarios.all()
    return ComentarioSerializer(comentarios, many=True).data


class ComentarioSerializer(serializers.ModelSerializer):
  class Meta:
    model = Comentario
    fields = ['id', 'autor', 'texto', 'fecha']