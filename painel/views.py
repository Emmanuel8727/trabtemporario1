from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto

# 1. Função principal do painel (esta era a que estava faltando!)
def painel(request):
    produtos = Produto.objects.all() # Busca todos os produtos cadastrados
    context = {'produtos': produtos}
    return render(request, 'painel/home.html', context) # Ajuste o caminho do seu HTML do painel se precisar

# 2. Função para cadastrar o produto
def cadastrar_produto(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        preco = request.POST.get('preco')
        categoria = request.POST.get('categoria')
        
        Produto.objects.create(
            nome=nome,
            descricao=descricao,
            preco=preco,
            categoria=categoria
        )
        return redirect('painel')

    return render(request, 'painel/cadastrar_produto.html')

# 3. Função para deletar o produto
def deletarproduto(request, id):
    produto = get_object_or_404(Produto, id=id)
    produto.delete()
    return redirect('cadastrar')