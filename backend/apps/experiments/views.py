from rest_framework import viewsets, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Experiment
from .serializers import ExperimentSerializer


class ExperimentViewSet(viewsets.ViewSet):

    # 전체 목록 조회
    def list(self, request):
        experiments = Experiment.objects.all()
        serializer = ExperimentSerializer(experiments, many=True)
        return Response(serializer.data)

    # 상세 조회
    def retrieve(self, request, pk=None):
        experiment = get_object_or_404(Experiment, pk=pk)
        serializer = ExperimentSerializer(experiment)
        return Response(serializer.data)

    # 실험 생성
    def create(self, request):
        serializer = ExperimentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    # 전체 수정
    def update(self, request, pk=None):
        experiment = get_object_or_404(Experiment, pk=pk)

        serializer = ExperimentSerializer(
            experiment,
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    # 부분 수정
    def partial_update(self, request, pk=None):
        experiment = get_object_or_404(Experiment, pk=pk)

        serializer = ExperimentSerializer(
            experiment,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    # 삭제
    def destroy(self, request, pk=None):
        experiment = get_object_or_404(Experiment, pk=pk)
        experiment.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )