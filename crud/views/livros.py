# crud/views/livros.py
from django.shortcuts import render, redirect, get_object_or_404
from crud.models.livros import Livro
from django.db.models import Q


def listar_livros(request):
    q = (request.GET.get("q") or "").strip()

    livros = Livro.objects.all()

    if q:
        base = (
            Q(titulo__icontains=q)
            | Q(autor__icontains=q)
            | Q(editora__icontains=q)
            | Q(resumo__icontains=q)
        )
        if q.isdigit():
            base = base | Q(ano_publicacao=int(q)) | Q(paginas=int(q))
        livros = livros.filter(base)

    livros = livros.order_by("titulo")

    context = {
        "livros": livros,
        "q": q,
        "total": livros.count(),
    }
    return render(request, "listar.html", context)


def detalhes_livro(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)
    return render(request, "detalhes.html", {"livro": livro})


def editar_livro(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)

    if request.method == "POST":
        livro.titulo = request.POST.get("titulo", "").strip()
        livro.autor = request.POST.get("autor", "").strip()
        livro.editora = request.POST.get("editora", "").strip()

        ano_publicacao = request.POST.get("ano_publicacao")
        paginas = request.POST.get("paginas")
        livro.ano_publicacao = int(ano_publicacao) if ano_publicacao else None
        livro.paginas = int(paginas) if paginas else None

        livro.resumo = request.POST.get("resumo", "").strip()
        livro.save()
        return redirect("crud:detalhes_livro", livro_id=livro.id)

    return render(request, "editar.html", {"livro": livro})


def deletar_livro(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)

    if request.method == "POST":
        livro.delete()
        return redirect("crud:listar_livros")

    return render(request, {"livro": livro})


def novo_livro(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo", "").strip()
        autor = request.POST.get("autor", "").strip()
        editora = request.POST.get("editora", "").strip()

        ano_publicacao = request.POST.get("ano_publicacao")
        paginas = request.POST.get("paginas")
        ano_publicacao = int(ano_publicacao) if ano_publicacao else None
        paginas = int(paginas) if paginas else None

        resumo = request.POST.get("resumo", "").strip()

        livro = Livro.objects.create(
            titulo=titulo,
            autor=autor,
            editora=editora,
            ano_publicacao=ano_publicacao,
            paginas=paginas,
            resumo=resumo,
        )
        return redirect("crud:detalhes_livro", livro_id=livro.id)

    return render(request, "novo.html")
