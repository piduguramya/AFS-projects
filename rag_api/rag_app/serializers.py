from rest_framework import serializers

class QuerySerializer(serializers.Serializer):
    query = serializers.CharField()

class ResponseSerializer(serializers.Serializer):
    answer = serializers.CharField()