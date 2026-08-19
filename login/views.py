from django.shortcuts import render, redirect  # Corrigido: importação única
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def login_view(request):
    if request.method == 'POST':
        usuario = request.POST.get('usuario')
        senha = request.POST.get('senha')

        # Autentica o usuário no banco de dados
        user = authenticate(request, username=usuario, password=senha)
        print(f"Autenticando usuário: {usuario}, Senha: {senha}, Resultado: {user}")

        if user is not None:
            login(request, user)  # Cria a sessão do usuário
            return redirect('painel')  # Redireciona para a página do painel
        else:
            messages.error(request, 'Usuário ou senha inválidos.')

    return render(request, 'login/login.html')


def logout_view(request):
    logout(request)
    return redirect('home')
