from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    short_title = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = '__all__'
        # тут он принимает все поля 
        read_only_fields = ('id', 'owner', 'created_at')

    def get_short_title(self, obj):
        return obj.title[:10]
