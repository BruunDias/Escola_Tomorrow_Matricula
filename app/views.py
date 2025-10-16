from django.shortcuts import render
from .models import Aluno

def lista_alunos(request):
    alunos = Aluno.objects.order_by('-criado_em')  # mais recentes primeiro
    return render(request, 'lista.html', {'alunos': alunos})
