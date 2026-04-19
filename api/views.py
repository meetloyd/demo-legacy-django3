from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from billing.models import Invoice
from .serializers import UserSerializer, InvoiceSerializer


# Old pattern: function-based API views (not ViewSets)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    """Current user profile."""
    return Response(UserSerializer(request.user).data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_invoices(request):
    """List current user's invoices."""
    invoices = Invoice.objects.filter(user=request.user)
    return Response(InvoiceSerializer(invoices, many=True).data)
