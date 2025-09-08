from django.urls import path
from .views import UserRegistrationView, UserLoginView, UserProfileView, GoogleLoginView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
# from usuarios.views import GoogleLoginView

urlpatterns = [
    # path("api/auth/google-id-token/", GoogleLoginView.as_view(), name="google-id-login"),
    path('registro/', UserRegistrationView.as_view(), name='user-registration'),
    path('login/', UserLoginView.as_view(), name='user-login'),
    path('perfil/', UserProfileView.as_view(), name='user-profile'),
    path('google-login/', GoogleLoginView.as_view(), name="google-login"),

    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]