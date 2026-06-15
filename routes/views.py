from rest_framework.views import APIView
from rest_framework.response import Response

from .services import get_route


class RouteAPIView(APIView):

    def post(self, request):

        start = [-96.7970, 32.7767]   # Dallas
        finish = [-87.6298, 41.8781]  # Chicago

        route_data = get_route(start, finish)

        return Response(route_data)