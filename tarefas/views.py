# importa funções do django para exibir paginas
# procurara registros e redirecionar o usuarío
from django.shortcuts import render, redirect, get_object_or_404

# importação dos modelos dos projetos
from .models import Agendamento, Avalicao

# importa um formulario de importação
from .forms import AvaliacaoForm

# importa uma função para codificas nomes em URLs
from urllib.parse import quote

# Painel do prestador
def painel_prestador(request):
    # obtem o nome do prestador  enviado pela URL
    # se nenhum nome for informado, utiliza texto vazio
    prestador = request.GET.get('prestador', '').split()

    # busca o agendamento que pertencem ao prestador.
    # iexact faz a comparação sem diferenciar as maiusculas e minusculas
    agendamentos = Agendamento.objects.filter(
        prestador__iexact=prestador
    )

    # envia os agendamentos, o nome e as opções de status
    # para a pagina HTML
    return render(
        request,
        'servicos/painel_prestador.html',
        {
            'agendamentos': agendamentos,
            'prestador': prestador
        }
    )

# alterações de status
def alterar_status(request, id):
    # procura o agendamento pelo id
    # se não existir apresenta o erro 404
    agendamento = get_object_or_404(
        Agendamento,
        id=id
    )

    # verifica se o formulario foi enviado pelo metodo POST
    if request.method == 'POST':

        # obtem o novo  selecionado no formulario
        novo_status = request.POST.get('status')

        # cria uma lista com os status permitidos
        status_validos = [
            'Pendente',
            'Confirmado',
            'Concluído',
            'Cancelado'
        ]

        # verifica se o status enviado é permitido. 
        if novo_status in status_validos:

            # atualiza o status do agendamento
            agendamento.status = novo_status
            # salva a altreação no banco de dados
            agendamento.save()

    # retorna o prestador para seu painel
    # mantem o nome do prestador na url
    return redirect(
        f'/painel-prestador/?prestador={agendamento.prestador}'
    )

# função responsável pela area de agendamento do cliente
def meus_agendamentos(request):

    # obtem o nome do cliente informado na url
    cliente = request.GET.get('cliente', '')

    # busca todos os agendamentos pertencentes ao cliente
    # iexact ignora diferenças entre letras maiusculas e minusculas durante a comparação
    agendamentos = Agendamento.objects.filter(
        cliente__iexact=cliente
    )

    # abre uma pagina HTML dos agendamentos
    # envia a lista de agendamentos e o nome do cliente
    return render(
        request,
        'servicos/meus agendamentos.html',
        {
            'agendamentos': agendamentos,
            'cliente': cliente
        }
    )

# função responsavel pelo cadastro e avaliação
def avaliar_servicos(request, id):

    # procura o agendamento pelo ID
    agendamento = get_object_or_404(
        Agendamento,
        id=id
    )

    # verifica se o serviço foi concluido
    # senao impede a operação
    if agendamento.status != 'Concluído':

        # reetornna o cliente para a pagina de agendamentos
        return redirect('/meus-agendamentos/?clientes=' + agendamento.cliente)

    # verifica se ja existe3 uma avaliação para esse agendamento
    # exists() retorna TRUE se encontrar algum registro
    if avaliacao.objects.filter(
        agendamento=agendamento
        ).exists():

        # impede o cadastro de segunda avaliação
        return redirect('/meus-agendamentos/?cliente=' + agendamento.cliente)

    # verifica se o formulario foi enviado
    if request.method == 'POST':

        # recebe os dados enviados pelo formulario
        form = AvaliacaoForm(request.POST)

        # verifica se os dados preenchidos são validos
        if form.is_valid():

            # prepara o objeto sem salvalo imediatamente
            avaliacao = form.save(commit=False)
            # relaciona a avaliação ao agendamento correspondente
            avaliacao.agendamento = agendamento
            # salva a avaliação no banco de dados
            avaliacao.save()

            # retorna a pagina inicial do cliente
            return redirect(
                '/meus-agendamentos/?cliente=' + agendamento.cliente
            )

    # caso a pagina seja aberta sem envio de formulario
    # cria um formulario vazio para preechimento
    else:

        form = AvaliacaoForm()

    # apresenta a pagina HTML de avaliação
    # envia o formulario e os dados de agendamento
    render(
        request,
        'servicos/avaliar_servico.html',
        {
            'form': form,
            'agendamento': agendamento
        }
    )