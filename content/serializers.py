from rest_framework import serializers
from .models import Regulation, Instruction


class RegulationSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)
    author_name = serializers.CharField(source='author.get_full_name', read_only=True)
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = Regulation
        fields = [
            'id', 'title', 'description', 'doc_type',
            'file', 'file_url', 'url', 'department', 'department_name',
            'is_published', 'author', 'author_name', 'created_at', 'updated_at',
        ]
        read_only_fields = ['author', 'created_at', 'updated_at']

    def get_file_url(self, obj):
        if obj.file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.file.url)
        return None

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user
        return super().create(validated_data)


class InstructionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instruction
        fields = ['id', 'question', 'answer', 'category', 'order', 'is_published', 'created_at']
