from rest_framework import viewsets
from rest_framework.response import Response


class ExperimentViewSet(viewsets.ViewSet):

    def list(self, request):
        return Response({"message": "실험 목록 조회"})