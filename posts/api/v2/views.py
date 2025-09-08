from rest_framework import generics, permissions, status
from rest_framework.response import Response
from drf_yasg.utils import swagger_auto_schema
from posts.models import Post, Categoria, Comentario
from .serializers import PostListSerializer, PostDetailSerializer, CategoriaSerializer, ComentarioSerializer

from django.http import JsonResponse

class PostListView(generics.ListAPIView):
  """
  Vista para listar todos los posts publicados
  """
  permission_classes = [permissions.AllowAny]
  serializer_class = PostListSerializer

  @swagger_auto_schema(
    operation_description="Lista todos los posts creados",
    responses={200: PostListSerializer(many=True)}
  )

  def get_queryset(self):
    queryset = Post.objects.filter(publicado=True).order_by('-fecha_creacion')

    return queryset
  
class PostDetailView(generics.RetrieveAPIView):
  """
  Vista para ver el detalle de un post específico
  """
  permission_classes = [permissions.AllowAny]
  serializer_class = PostDetailSerializer
  queryset = Post.objects.all()
  lookup_field = 'id'
  
class PostCreateView(generics.CreateAPIView):
  """
  Vista para crear un nuevo post (requiere autenticación)
  """
  permission_classes = [permissions.IsAuthenticated]
  serializer_class = PostListSerializer
    
  def perform_create(self, serializer):
    serializer.save(autor=self.request.user)


class PostUpdateView(generics.UpdateAPIView):
  """
  Vista para actualizar un post existente
  """
  permission_classes = [permissions.IsAuthenticated]
  serializer_class = PostDetailSerializer
  queryset = Post.objects.all()
  lookup_field = 'id'
  
  def perform_update(self, serializer):
    # Solo el autor o un administrador puede actualizar el post
    post = self.get_object()
    if post.autor != self.request.user and not self.request.user.is_staff:
      raise permissions.PermissionDenied("No tienes permiso para editar este post")
    serializer.save()


class PostDeleteView(generics.DestroyAPIView):
  """
  Vista para eliminar un post
  """
  permission_classes = [permissions.IsAuthenticated]
  queryset = Post.objects.all()
  lookup_field = 'id'
  
  def perform_destroy(self, instance):
    # Solo el autor o un administrador puede eliminar el post
    if instance.autor != self.request.user and not self.request.user.is_staff:
      raise permissions.PermissionDenied("No tienes permiso para eliminar este post")
    instance.delete()


class CategoriaListView(generics.ListAPIView):
  """
  Vista para listar todas las categorías
  """
  permission_classes = [permissions.AllowAny]
  serializer_class = CategoriaSerializer
  queryset = Categoria.objects.all()

class ComentarioCreateView(generics.CreateAPIView):
  """
  Vista para crear un comentario en un post
  """
  permission_classes = [permissions.AllowAny]
  serializer_class = ComentarioSerializer
  queryset = Comentario.objects.all()
  
  def perform_create(self, serializer):
    post_id = self.kwargs.get('post_id')
    post = Post.objects.get(id=post_id)
    serializer.save(post=post)

class ComentarioListView(generics.ListAPIView):
  """
  Vista para listar comentarios de un post
  """
  permission_classes = [permissions.AllowAny]
  serializer_class = ComentarioSerializer

  def get_queryset(self):
    post_id = self.kwargs.get('post_id')
    return Comentario.objects.filter(post_id=post_id)
