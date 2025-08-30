from django.shortcuts import render,redirect
import random
import string

url_key = {}
data = {}

# métodos/funções
def geradorCodigo(tamanho_url = 6):
    caracteres = string.ascii_letters + string.digits
    return ''.join(random.choice(caracteres) for _ in range(tamanho_url))

# Create your views here.
def home(request):
    get_url = request.POST.get('get_url')

    codigo = geradorCodigo()
    url_key[codigo] = get_url
    data['url_longa'] = get_url

    if get_url:
        url_curta = f'http://127.0.0.1:8000/{codigo}'
        data['url_curta'] = url_curta

    return render(request, 'encurtador/main.html', data)

def redirecionamento(request, codigo):
    url = url_key.get(codigo) # ou ent url_key[codigo]
    if url:
        return redirect(url)
    return render(request, 'encurtador/404.html', status=404)