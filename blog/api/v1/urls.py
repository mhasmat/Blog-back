from django.urls import path, include

urlpatterns = [
  path('posts/', include('posts.api.v1.urls')),
]