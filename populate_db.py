# populate_db.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto_blog.settings')
django.setup()

from posts.models import Post, Categoria
from django.contrib.auth.models import User

def populate():
    # Crear usuarios de prueba
    user1, created = User.objects.get_or_create(
        username='autor1',
        defaults={'email': 'autor1@example.com', 'password': 'testpass123'}
    )
    user2, created = User.objects.get_or_create(
        username='autor2', 
        defaults={'email': 'autor2@example.com', 'password': 'testpass123'}
    )
    
    # Crear categorías
    categorias = [
        {'nombre': 'Tecnología'},
        {'nombre': 'Deportes'},
        {'nombre': 'Ciencia'},
        {'nombre': 'Arte'},
        {'nombre': 'Política'},
    ]
    
    for cat_data in categorias:
        Categoria.objects.get_or_create(**cat_data)
    
    # Crear posts de prueba
    posts = [
        {
            'titulo': 'Introducción a Django REST Framework',
            'contenido': 'Django REST Framework es un poderoso toolkit para construir APIs Web...',
            'autor': user1,
            'publicado': True,
            'categoria': Categoria.objects.get(nombre='Tecnología')
        },
        {
            'titulo': 'Los mejores ejercicios para correr',
            'contenido': 'Correr es una excelente forma de mantenerse en forma. Aquí algunos tips...',
            'autor': user2,
            'publicado': True,
            'categoria': Categoria.objects.get(nombre='Deportes')
        },
        {
            'titulo': 'Avances en inteligencia artificial',
            'contenido': 'La IA está revolucionando diversos campos de la ciencia y tecnología...',
            'autor': user1,
            'publicado': True,
            'categoria': Categoria.objects.get(nombre='Ciencia')
        },
        {
            'titulo': 'El impresionismo en el arte moderno',
            'contenido': 'El movimiento impresionista cambió para siempre la forma de ver el arte...',
            'autor': user2,
            'publicado': False,  # Este no estará publicado inicialmente
            'categoria': Categoria.objects.get(nombre='Arte')
        },
    ]
    
    for post_data in posts:
        Post.objects.get_or_create(
            titulo=post_data['titulo'],
            defaults=post_data
        )
    
    print("Base de datos poblada con éxito!")
    print(f"Usuarios creados: {User.objects.count()}")
    print(f"Categorías creadas: {Categoria.objects.count()}")
    print(f"Posts creados: {Post.objects.count()}")
    print(f"Posts publicados: {Post.objects.filter(publicado=True).count()}")

if __name__ == '__main__':
    populate()