from rest_framework import serializers
from .models import Department


class DepartmentSerializer(serializers.ModelSerializer):
    user_count = serializers.SerializerMethodField()
    production_count = serializers.SerializerMethodField()

    class Meta:
        model = Department
        fields = ['id', 'name', 'description', 'created_at', 'user_count', 'production_count']
        read_only_fields = ['id', 'created_at']

    def get_user_count(self, obj):
        return obj.user_set.count()

    def get_production_count(self, obj):
        return obj.production_records.count()
