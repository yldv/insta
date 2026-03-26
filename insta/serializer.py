from rest_framework import serializers

from insta.models import Insta


class InstaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Insta
        fields = ('id', 'username', 'password')