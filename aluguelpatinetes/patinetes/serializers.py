from rest_framework import serializers

from .models import Patinete


class PatinetesSerializer(serializers.ModelSerializer):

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
