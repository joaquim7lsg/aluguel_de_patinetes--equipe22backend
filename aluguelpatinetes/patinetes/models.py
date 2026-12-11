from django.db import models
from django.utils import timezone


class Estacao(models.Model):
    nome = models.CharField(max_length=80)
    endereco = models.CharField(max_length=200)
    capacidade = models.PositiveIntegerField()
    ativa = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Patinete(models.Model):
    codigo = models.CharField(
        max_length=20,
        unique=True,
        error_messages={"unique": "Já existe um patinete com este código."},
    )
    modelo = models.CharField(max_length=100)
    bateria_percentual = models.IntegerField(default=100)
    em_uso = models.BooleanField(default=False)
    estacao = models.ForeignKey(
        Estacao,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="patinetes",
    )
    total_km = models.DecimalField(max_digits=8, decimal_places=1, default=0)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["codigo"]

    def __str__(self):
        return f"{self.codigo} - {self.modelo}"


class Usuario(models.Model):
    nome = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    cpf = models.CharField(max_length=11, unique=True)
    saldo = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Corrida(models.Model):
    patinete = models.ForeignKey(
        Patinete, on_delete=models.PROTECT, related_name="corridas"
    )
    usuario = models.ForeignKey(
        Usuario, on_delete=models.PROTECT, related_name="corridas"
    )
    inicio = models.DateTimeField(default=timezone.now)
    fim = models.DateTimeField(null=True, blank=True)
    distancia_km = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    valor = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    class Meta:
        ordering = ["-inicio"]

    def __str__(self):
        return f"Corrida {self.pk}: {self.usuario} em {self.patinete}"