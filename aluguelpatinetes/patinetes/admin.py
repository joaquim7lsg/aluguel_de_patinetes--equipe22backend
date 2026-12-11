from django.contrib import admin
from .models import Corrida, Estacao, Patinete, Usuario


@admin.register(Estacao)
class EstacaoAdmin(admin.ModelAdmin):
    list_display = ["nome", "endereco", "capacidade", "ativa"]
    list_filter = ["ativa"]
    search_fields = ["nome", "endereco"]


@admin.register(Patinete)
class PatineteAdmin(admin.ModelAdmin):
    list_display = ["codigo", "modelo", "bateria_percentual", "em_uso", "estacao", "total_km"]
    list_filter = ["em_uso", "modelo", "estacao"]
    search_fields = ["codigo", "modelo", "estacao__nome"]
    readonly_fields = ["data_cadastro"]
    list_per_page = 20


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ["nome", "email", "cpf", "saldo"]
    search_fields = ["nome", "email", "cpf"]


@admin.register(Corrida)
class CorridaAdmin(admin.ModelAdmin):
    list_display = ["id", "patinete", "usuario", "inicio", "fim", "distancia_km", "valor"]
    list_filter = ["inicio", "patinete"]
    search_fields = ["patinete__codigo", "usuario__nome"]