from django.db.models import Avg
from django.db.models.deletion import ProtectedError
from django.http import Http404
from django.utils import timezone
from django.db import transaction

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import APIException, NotFound, ValidationError

from .models import Patinete, Estacao, Usuario, Corrida
from .serializers import PatineteSerializer, EstacaoSerializer, UsuarioSerializer, CorridaSerializer


class ProtectedDeleteConflict(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = (
        "Não é possível excluir este registro porque está vinculado a uma ou "
        "mais corridas."
    )
    default_code = "protected_delete"


class ProtectedDeleteViewSetMixin:
    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError as error:
            raise ProtectedDeleteConflict() from error


@api_view(['GET'])
def patinetes_resumo(request):
    patinetes_em_uso = Patinete.objects.filter(em_uso=True)
    media_bateria = patinetes_em_uso.aggregate(
        media=Avg("bateria_percentual")
    )["media"]

    return Response(
        {
            "quantidade_em_uso": patinetes_em_uso.count(),
            "media_bateria_em_uso": round(media_bateria or 0, 2),
        },
        status=status.HTTP_200_OK,
    )


class PatineteViewSet(ProtectedDeleteViewSetMixin, viewsets.ModelViewSet):
    serializer_class = PatineteSerializer

    def get_queryset(self):
        queryset = Patinete.objects.all()

        if self.action != "list":
            return queryset

        em_uso = self.request.query_params.get('em_uso')

        if em_uso is not None:
            valor = em_uso.strip().lower()
            if valor in ('true', '1'):
                queryset = queryset.filter(em_uso=True)
            elif valor in ('false', '0'):
                queryset = queryset.filter(em_uso=False)
            else:
                raise ValidationError({
                    "em_uso": "Informe true, false, 1 ou 0."
                })

        bateria_minima = self.request.query_params.get("bateria_minima")
        if bateria_minima is not None:
            try:
                minimo = int(bateria_minima)
            except ValueError:
                raise ValidationError({
                    "bateria_minima": "Informe um número inteiro."
                })
            queryset = queryset.filter(bateria_percentual__gte=minimo)

        estacao_id = self.request.query_params.get("estacao")
        if estacao_id is not None:
            try:
                estacao_id_int = int(estacao_id)
            except ValueError:
                raise ValidationError({
                    "estacao": "Informe um id de estação inteiro."
                })
            queryset = queryset.filter(estacao__id=estacao_id_int)

        return queryset

    def get_object(self):
        try:
            return super().get_object()
        except Http404 as error:
            raise NotFound("Patinete não encontrado.") from error

    @action(detail=True, methods=['post'])
    def iniciar_corrida(self, request, pk=None):
        patinete = self.get_object()

        if patinete.em_uso:
            return Response(
                {'detail': 'O patinete já está em uso.'},
                status=status.HTTP_409_CONFLICT,
            )

        if patinete.bateria_percentual < 15:
            return Response(
                {'detail': 'Bateria insuficiente para iniciar a corrida (mínimo de 15%).'},
                status=status.HTTP_409_CONFLICT,
            )

        patinete.em_uso = True
        patinete.save(update_fields=['em_uso'])

        serializer = self.get_serializer(patinete)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"])
    def finalizar_corrida(self, request, pk=None):
        with transaction.atomic():
            patinete = self.get_object()
            patinete = Patinete.objects.select_for_update().get(pk=patinete.pk)
            corridas_ativas = list(
                Corrida.objects.select_for_update()
                .filter(patinete=patinete, fim__isnull=True)
                .order_by("pk")
            )

            if len(corridas_ativas) != 1:
                return Response(
                    {
                        "detail": (
                            "É necessário haver exatamente uma corrida ativa "
                            "para este patinete."
                        )
                    },
                    status=status.HTTP_409_CONFLICT,
                )

            corrida = corridas_ativas[0]
            corrida.fim = timezone.now()
            corrida.save(update_fields=["fim"])

            patinete.em_uso = False
            patinete.save(update_fields=["em_uso"])

        return Response(
            CorridaSerializer(corrida).data,
            status=status.HTTP_200_OK,
        )
    
    

    

class EstacaoViewSet(viewsets.ModelViewSet):
    serializer_class = EstacaoSerializer
    queryset = Estacao.objects.all()

class UsuarioViewSet(ProtectedDeleteViewSetMixin, viewsets.ModelViewSet):
    serializer_class = UsuarioSerializer
    queryset = Usuario.objects.all()

class CorridaViewSet(viewsets.ModelViewSet):
    serializer_class = CorridaSerializer
    queryset = Corrida.objects.all()

