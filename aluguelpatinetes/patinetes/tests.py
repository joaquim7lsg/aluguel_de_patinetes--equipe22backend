from django.test import TestCase

from .models import Patinete
from .serializers import PatinetesSerializer


class PatineteModelTest(TestCase):
    def test_str_retorna_codigo_e_modelo(self):
        patinete = Patinete.objects.create(
            codigo="PAT001", modelo="Xiaomi M365"
        )
        self.assertEqual(str(patinete), "PAT001 - Xiaomi M365")

    def test_valores_padrao(self):
        patinete = Patinete.objects.create(
            codigo="PAT002", modelo="Xiaomi M365"
        )
        self.assertEqual(patinete.bateria_percentual, 100)
        self.assertFalse(patinete.em_uso)
        self.assertEqual(patinete.total_km, 0)


class PatinetesSerializerTest(TestCase):
    def dados_validos(self, **extra):
        dados = {
            "codigo": "PAT001",
            "modelo": "Xiaomi M365",
            "bateria_percentual": 80,
            "em_uso": False,
            "total_km": "0.0",
        }
        dados.update(extra)
        return dados

    def test_dados_validos(self):
        serializer = PatinetesSerializer(data=self.dados_validos())
        self.assertTrue(serializer.is_valid(), serializer.errors)

    def test_bateria_acima_de_100_e_invalida(self):
        serializer = PatinetesSerializer(data=self.dados_validos(bateria_percentual=101))
        self.assertFalse(serializer.is_valid())
        self.assertIn("bateria_percentual", serializer.errors)

    def test_bateria_negativa_e_invalida(self):
        serializer = PatinetesSerializer(data=self.dados_validos(bateria_percentual=-1))
        self.assertFalse(serializer.is_valid())
        self.assertIn("bateria_percentual", serializer.errors)

    def test_codigo_duplicado_e_invalido(self):
        Patinete.objects.create(
            codigo="PAT001", modelo="Xiaomi M365"
        )
        serializer = PatinetesSerializer(data=self.dados_validos())
        self.assertFalse(serializer.is_valid())
        self.assertIn("codigo", serializer.errors)
