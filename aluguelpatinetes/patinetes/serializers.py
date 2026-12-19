from rest_framework import serializers

from .models import Estacao, Patinete, Usuario, Corrida


class PatineteSerializer(serializers.ModelSerializer):
    estacao = serializers.PrimaryKeyRelatedField(
        queryset=Estacao.objects.all(),
        required=False,
        allow_null=True,
        error_messages={
            "does_not_exist": "A estação com o id informado não existe.",
        },
    )

    class Meta:

        model = Patinete
        fields = [
            "id",
            "codigo",
            "modelo",
            "bateria_percentual",
            "em_uso",
            "estacao",
            "total_km",
            "data_cadastro",
        ]

        read_only_fields = ["id", "data_cadastro"]

    def validate_bateria_percentual(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError(
                "O percentual da bateria deve estar entre 0 e 100."
            )
        return value

    def validate_total_km(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "A quilometragem total não pode ser negativa."
            )
        return value

    def validate_codigo(self, value):
        codigo_limpo = value.strip().upper()
        queryset = Patinete.objects.filter(codigo__iexact=codigo_limpo)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "Já existe um patinete cadastrado com este código."
            )

        return codigo_limpo


class EstacaoSerializer(serializers.ModelSerializer):
    class Meta:

        model = Estacao
        fields = [
            "id",
            "nome",
            "endereco",
            "capacidade",
            "ativa",        
        ]

        read_only_fields = ["id"]



class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:

        model = Usuario
        fields = [
            "id",
            "nome",
            "email",
            "cpf",
            "saldo",        
        ]

        read_only_fields = ["id"]

class CorridaSerializer(serializers.ModelSerializer):
    class Meta:

        model = Corrida
        fields = [
            "id",
            "patinete",
            "usuario",
            "inicio",
            "fim",
            "distancia_km",
            "valor",
        ]

        read_only_fields = ["id"]