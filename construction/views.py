from rest_framework.viewsets import ModelViewSet
from .models import Client, Project, Work
from .serializers import ClientSerializer, ProjectSerializer, WorkSerializer

class ClientViewSet(ModelViewSet):
    queryset = Client.objects.order_by('id')
    serializer_class = ClientSerializer

class ProjectViewSet(ModelViewSet):
    queryset = Project.objects.order_by('id')
    serializer_class = ProjectSerializer

class WorkViewSet(ModelViewSet):
    queryset = Work.objects.order_by('id')
    serializer_class = WorkSerializer
