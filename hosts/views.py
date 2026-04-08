from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
import subprocess
from .models import City, IDC, Host
from .serializers import CitySerializer, IDCSerializer, HostSerializer

class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer

class IDCViewSet(viewsets.ModelViewSet):
    queryset = IDC.objects.all()
    serializer_class = IDCSerializer

class HostViewSet(viewsets.ModelViewSet):
    queryset = Host.objects.all()
    serializer_class = HostSerializer

    @action(detail=True, methods=['get'])
    def ping(self, request, pk=None):
        host = self.get_object()
        ip = host.ip
        try:
            # Linux/Unix ping 命令：-c 1 发送1个包，-W 1 超时1秒
            result = subprocess.run(
                ['ping', '-c', '1', '-W', '1', ip],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=2
            )
            reachable = result.returncode == 0
        except Exception:
            reachable = False
        return Response({'host_id': host.id, 'ip': ip, 'reachable': reachable})