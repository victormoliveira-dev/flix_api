from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from actors.models import Actors
from actors.serializers import ActorSerializers
from app.permissions import GlobalDefaultPermission


class ActorCreateListView(generics.ListCreateAPIView):
    permission_classes = (IsAuthenticated, GlobalDefaultPermission,)
    queryset = Actors.objects.all()
    serializer_class = ActorSerializers


class ActorReatrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = (IsAuthenticated, GlobalDefaultPermission,)
    queryset = Actors.objects.all()
    serializer_class = ActorSerializers
