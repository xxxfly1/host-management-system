from rest_framework import serializers
from .models import City, IDC, Host

class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'

class IDCSerializer(serializers.ModelSerializer):
    city_name = serializers.ReadOnlyField(source='city.name')
    class Meta:
        model = IDC
        fields = '__all__'

class HostSerializer(serializers.ModelSerializer):
    idc_name = serializers.ReadOnlyField(source='idc.name')
    city_name = serializers.ReadOnlyField(source='idc.city.name')
    class Meta:
        model = Host
        fields = ['id', 'hostname', 'ip', 'idc', 'idc_name', 'city_name',
                  'last_password_change', 'created_at']
        read_only_fields = ['last_password_change', 'created_at']