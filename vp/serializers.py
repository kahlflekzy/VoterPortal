# vp/serializers.py
from rest_framework import serializers
from vp.models import Voter


class VoterSerializer(serializers.ModelSerializer):
    vin = serializers.CharField(
        max_length=19,
        min_length=19,
        error_messages={
            'min_length': 'VIN must be exactly 19 characters long.',
            'max_length': 'VIN must be exactly 19 characters long.',
        }
    )

    ban = serializers.CharField(
        max_length=10,
        min_length=10,
        error_messages={
            'min_length': 'BAN must be exactly 10 characters long.',
            'max_length': 'BAN must be exactly 10 characters long.',
        }
    )

    class Meta:
        model = Voter
        fields = ['id', 'first_name', 'middle_name', 'surname', 'vin', 'ban']