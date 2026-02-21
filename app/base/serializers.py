from rest_framework import serializers
from .models import Project, Task


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "title", "created_at"]

    def validate_title(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError("Минимум 3 символа.")
        return value


class ProjectDetailSerializer(serializers.ModelSerializer):
    tasks_count = serializers.SerializerMethodField()
    done_tasks_count = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ["id", "title", "created_at", "tasks_count", "done_tasks_count"]

    def get_tasks_count(self, obj):
        return obj.tasks.count()

    def get_done_tasks_count(self, obj):
        return obj.tasks.filter(is_done=True).count()

    def validate_title(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError("Минимум 3 символа.")
        return value


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = [
            "id",
            "project",
            "title",
            "description",
            "is_done",
            "priority",
            "created_at",
            "owner",
        ]
        read_only_fields = ["id", "created_at", "owner"]

    def validate_title(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError("Минимум 3 символа.")
        return value

    def validate_priority(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("priority должен быть от 1 до 5.")
        return value

    def validate_description(self, value):
        if value is None:
            return ""
        if len(value) > 500:
            raise serializers.ValidationError("Максимум 500 символов.")
        return value

    def validate(self, attrs):
        instance = getattr(self, "instance", None)

        description = attrs.get("description", instance.description if instance else "")
        is_done = attrs.get("is_done", instance.is_done if instance else False)

        if is_done is True and (description is None or description.strip() == ""):
            raise serializers.ValidationError(
                {"is_done": "Нельзя поставить is_done=True если description пустая."}
            )
        return attrs