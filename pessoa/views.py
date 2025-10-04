from django.shortcuts import render, redirect, get_object_or_404
from .models import Pessoa

# Create your views here.
def index(request):
    pessoas = Pessoa.objects.all()
    return render(request, 'index.html', {'pessoas': pessoas})


def salvar_pessoa(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        idade = request.POST.get('idade')
        email = request.POST.get('email')
        telefone = request.POST.get('telefone')
        endereco = request.POST.get('endereco')

        Pessoa.objects.create(
            nome=nome,
            idade=idade,
            email=email,
            telefone=telefone,
            endereco=endereco
        )
        return redirect('index')
    else:
        return redirect('index')

def editar_pessoa(request, pessoa_id):
    pessoa = get_object_or_404(Pessoa, id=pessoa_id)

    if request.method == 'POST':
        pessoa.nome = request.POST.get('nome')
        pessoa.idade = request.POST.get('idade')
        pessoa.email = request.POST.get('email')
        pessoa.telefone = request.POST.get('telefone')
        pessoa.endereco = request.POST.get('endereco')
        pessoa.save()
        return redirect('index')

    # Se for GET, mostra o formulário preenchido
    return render(request, 'editar_pessoa.html', {'pessoa': pessoa})


def deletar_pessoa(request, pessoa_id):
    pessoa = get_object_or_404(Pessoa, id=pessoa_id)
    if request.method == 'POST':
        pessoa.delete()
        return redirect('index')
    return render(request, 'confirmar_delete.html', {'pessoa': pessoa})
