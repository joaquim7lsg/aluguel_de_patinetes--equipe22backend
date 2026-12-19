from django.urls import path, include

from . import views

from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r"patinetes", views.PatineteViewSet, basename="patinete")
router.register(r"estacoes", views.EstacaoViewSet, basename="estacao")
router.register(r"usuarios", views.UsuarioViewSet, basename="usuario")
router.register(r"corridas", views.CorridaViewSet, basename="corrida")

urlpatterns = [
    path('patinetes/resumo/', views.patinetes_resumo, name="patinetes-resumo"),
    path('', include(router.urls))
]
