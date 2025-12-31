from django.shortcuts import render

from rest_framework.response import Response
from django.views.generic import TemplateView
from rest_framework.views import APIView
from . import Engine

class chat_api_view(APIView):
    def post(self, request):
        ch=request.data.get("prompt")
        ch=ch+",if the product existe put the link of product in that form html <a href='link'>name of product</a>"
        engine =  Engine.EngineSessionHandler()
        pk = request.user.id
        r= engine.query(pk,ch)
        return Response(r.response)