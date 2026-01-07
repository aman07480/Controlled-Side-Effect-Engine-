# views.py
from side_effects.models import SideEffect

class OrderAPIView(APIView):

    def post(self, request):
        order = create_order(request.data)

        SideEffect.objects.create(
            type="SEND_EMAIL",
            payload={"order_id": order.id}
        )

        return Response({"status": "order created"})
