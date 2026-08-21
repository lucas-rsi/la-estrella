from django.shortcuts import render
from .models import Produto

def listar_produtos(request):
    produtos = Produto.objects.all()
    return render(
        request,'produtos/lista.html',
        {'produtos':produtos}
    )
# Create your views here.
def criar_produto(request):
    if request.method == "POST":
        form = ProdutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(listar_produtos)

    else:
        form = ProdutoForm()
        return render(request,
                      'produtos/formulario.html',
                      {'form':form})
