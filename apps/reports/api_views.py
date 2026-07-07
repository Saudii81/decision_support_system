from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.accounts.permissions import CanViewReports


class ReportExportAPIView(APIView):
    permission_classes = [CanViewReports]

    def post(self, request):
        report_type = request.data.get('type', 'production')
        data = request.data.get('data', {})
        return Response({
            'message': f'{report_type} report export initiated',
            'status': 'success'
        })
