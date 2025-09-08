from django.urls import path
from . import views

urlpatterns = [
  path('posts/', views.PostListView.as_view(), name='post-list'),
  path('posts/create/', views.PostCreateView.as_view(), name='post-create'),
  path('posts/<int:id>/', views.PostDetailView.as_view(), name='post-detail'),
  path('posts/<int:id>/update/', views.PostUpdateView.as_view(), name='post-update'),
  path('posts/<int:id>/delete/', views.PostDeleteView.as_view(), name='post-delete'),
  path('categorias/', views.CategoriaListView.as_view(), name='categoria-list'),
  path('posts/<int:post_id>/comentarios/', views.ComentarioListView.as_view(), name='comentario-list'),
  path('posts/<int:post_id>/comentarios/create/', views.ComentarioCreateView.as_view(), name='comentario-create'),
]