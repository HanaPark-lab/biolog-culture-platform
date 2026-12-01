from rest_framework import viewsets
from rest_framework.response import Response


class CultureLogViewSet(viewsets.ViewSet):

    def list(self, request):
        return Response({"message": "배양일지 목록 조회"})