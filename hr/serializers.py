from rest_framework import serializers
from .models import Kingdom, KingdomTest

class KingdomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kingdom
        fields = ["id", "name"]

class KingdomTestSerializer(serializers.ModelSerializer):
    class Meta:
        model = KingdomTest
        fields = ["id", "kingdom", "code", "questions"]
