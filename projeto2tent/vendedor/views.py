from django.shortcuts import render
from django.http import JsonResponse, HttpResponseNotAllowed
from.models import tabela
# Create your views here.
def listar_vendedores(request):
    if request.method != "GET":
        return HttpResponseNotAllowed(["GET"])
    vendedores = tabela.objects.all().order_by("nome").values("id","nome","email","ativo")
    return JsonResponse(list(vendedores), safe=False)