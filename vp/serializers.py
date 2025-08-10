# vp/serializers.py
from rest_framework import serializers
from vp.models import Voter


class VoterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Voter
        fields = ['id', 'first_name', 'middle_name', 'surname', 'vin', 'ban']