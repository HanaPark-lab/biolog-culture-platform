from django.shortcuts import get_object_or_404

from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from rest_framework import status

from .models import Experiment
from .serializers import ExperimentSerializer


class ExperimentPagination(PageNumberPagination):

    page_size = 6
    page_size_query_param = "page_size"
    max_page_size = 20


class ExperimentViewSet(ViewSet):

    # 1. 실험 목록 조회
    def list(self, request):
        queryset = Experiment.objects.all().order_by("-id")

        paginator = ExperimentPagination()
        page = paginator.paginate_queryset(
            queryset,
            request,
        )

        serializer = ExperimentSerializer(
            page,
            many=True,
        )

        return paginator.get_paginated_response(
            serializer.data
        )

    # 2. 실험 상세 조회
    def retrieve(self, request, pk=None):
        experiment = get_object_or_404(
            Experiment,
            pk=pk,
        )

        serializer = ExperimentSerializer(experiment)

        return Response(serializer.data)

    # 3. 실험 생성
    def create(self, request):
        serializer = ExperimentSerializer(
            data=request.data,
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )

    # 4. 실험 전체 수정
    def update(self, request, pk=None):
        experiment = get_object_or_404(
            Experiment,
            pk=pk,
        )

        serializer = ExperimentSerializer(
            experiment,
            data=request.data,
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    # 5. 실험 일부 수정
    def partial_update(self, request, pk=None):
        experiment = get_object_or_404(
            Experiment,
            pk=pk,
        )

        serializer = ExperimentSerializer(
            experiment,
            data=request.data,
            partial=True,
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)

    # 6. 실험 삭제
    def destroy(self, request, pk=None):
        experiment = get_object_or_404(
            Experiment,
            pk=pk,
        )

        experiment.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT,
        )