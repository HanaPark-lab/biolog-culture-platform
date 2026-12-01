from rest_framework import viewsets
from rest_framework.response import Response


class CultureViewSet(viewsets.ViewSet):

    def list(self, request):
        return Response({"message": "배양체 목록 조회"})