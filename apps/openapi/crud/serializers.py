from rest_framework import serializers


class DynamicModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = None
        fields = "__all__"


def get_serializer_for_model(model, many=False):
    class _Serializer(DynamicModelSerializer):
        class Meta(DynamicModelSerializer.Meta):
            model = model

    return _Serializer(many=many)
