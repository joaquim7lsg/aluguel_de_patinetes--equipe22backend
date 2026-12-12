from django.contrib import admin
from django.urls import path, include

from . import views

from rest_framework.routers import DefaultRouter
from .views import PatineteViewSet


router = DefaultRouter()
router.register(r"patinetes", PatineteViewSet, basename="patinete")
router.register(r"estacoes", views.EstacaoViewSet, basename="estacao")
router.register(r"usuarios", views.UsuarioViewSet, basename="usuario")
router.register(r"corridas", views.CorridaViewSet, basename="corrida")

urlpatterns = [
    path('patinetes/resumo/', views.patinetes_resumo),
    path('', include(router.urls))
    ]
