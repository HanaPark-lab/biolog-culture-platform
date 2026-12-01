from django.shortcuts import get_object_or_404

from rest_framework.viewsets import ViewSet
from rest_framework.response import Response

from .models import User
from .serializers import UserSerializer


class UserViewSet(ViewSet):

    # 사용자 목록 조회
    def list(self, request):
        users = User.objects.all().order_by("id")

        serializer = UserSerializer(
            users,
            many=True,
        )

        return Response(serializer.data)

    # 특정 사용자 조회
    def retrieve(self, request, pk=None):
        user = get_object_or_404(User, pk=pk)

        serializer = UserSerializer(user)

        return Response(serializer.data)