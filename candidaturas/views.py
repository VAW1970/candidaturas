from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from .models import Vaga
from .forms import VagaForm


def dashboard(request):
    total = Vaga.objects.count()
    por_status = Vaga.objects.values('status').annotate(n=Count('id'))
    status_map = dict(Vaga.STATUS)
    dados_status = [
        {'status': status_map.get(i['status'], i['status']), 'n': i['n']}
        for i in por_status
    ]
    contagens = {item['status']: item['n'] for item in por_status}

    seis_meses = timezone.now().date() - timedelta(days=180)
    mensais = list(
        Vaga.objects.filter(data_candidatura__gte=seis_meses)
        .values('data_candidatura__month')
        .annotate(n=Count('id'))
        .order_by('data_candidatura__month')
    )

    context = {
        'total': total,
        'contagens': contagens,
        'dados_status': dados_status,
        'dados_mensais': mensais,
    }
    return render(request, 'candidaturas/dashboard.html', context)


def lista(request):
    status_filtro = request.GET.get('status')
    vagas = Vaga.objects.all()
    if status_filtro:
        vagas = vagas.filter(status=status_filtro)
    context = {
        'vagas': vagas,
        'status_atual': status_filtro,
        'statuses': Vaga.STATUS,
    }
    return render(request, 'candidaturas/lista.html', context)


def cadastro(request, pk=None):
    vaga = get_object_or_404(Vaga, pk=pk) if pk else None
    if request.method == 'POST':
        form = VagaForm(request.POST, request.FILES, instance=vaga)
        if form.is_valid():
            form.save()
            return redirect('detalhe', pk=form.instance.pk)
    else:
        form = VagaForm(instance=vaga)
    return render(
        request,
        'candidaturas/cadastro.html',
        {'form': form, 'editar': bool(vaga), 'vaga': vaga},
    )


def detalhe(request, pk):
    vaga = get_object_or_404(Vaga, pk=pk)
    return render(request, 'candidaturas/detalhe.html', {'vaga': vaga})


def excluir(request, pk):
    vaga = get_object_or_404(Vaga, pk=pk)
    if request.method == 'POST':
        vaga.curriculo.delete(save=False)
        vaga.delete()
        return redirect('lista')
    return redirect('detalhe', pk=pk)
