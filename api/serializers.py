from rest_framework import serializers
from accounts.models import User
from billing.models import Invoice


class UserSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'full_name', 'company', 'role']

    def get_full_name(self, obj):
        return obj.get_full_name()


class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = ['id', 'amount', 'status', 'paid_at', 'created_at']
