from django.urls import path
from . import views

urlpatterns = [
  path('', views.PostListView.as_view(), name='post-list'),
  path('create/', views.PostCreateView.as_view(), name='post-create'),
  path('<int:id>/', views.PostDetailView.as_view(), name='post-detail'),
  path('<int:id>/update/', views.PostUpdateView.as_view(), name='post-update'),
  path('<int:id>/delete/', views.PostDeleteView.as_view(), name='post-delete'),
  
  # todo: pasar a una app nueva 'categorias'
  # path('categorias/', views.CategoriaListView.as_view(), name='categoria-list'),

  path('<int:post_id>/comentarios/', views.ComentarioListView.as_view(), name='comentario-list'),
  path('<int:post_id>/comentarios/create/', views.ComentarioCreateView.as_view(), name='comentario-create'),
]