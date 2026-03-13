from django.urls import path
from .views import registration, login_view, logout_view


urlpatterns = [
    path('register/', registration, name = 'registration'),
    path('login/', login_view, name = 'login'),
    path('logout/', logout_view, name = 'logout')

    ]
