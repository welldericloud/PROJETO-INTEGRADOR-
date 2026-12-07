# importa a função path para manipular rotas
from django.urls import path

# impora as funções dos views 
from . import views

# lista dos endereços disponiveis na aplicação
urlpatterns = [

    # endereco do painel do prestador, executa a função do
    path(
        'painel-prestador',
        views.painel_prestador,
        name='painel_prestador'
    ),

    # endereço para alterar so stats de agendamento
    # <int:id> recebe  o numero identificador do agendamento
    path(
        'alterar-status/<int:id>/',
        views.alterar_status,
        name='alterar_status'
    ),

    # endereço da area de agendamentos do cliente
    path(
        'meus-agendamentos/',
        views.meus_agendamentos,
        name='meus_agendamentos'
    ),

    # endereço para realizar uma avaliação
    # recebe o ID do agendamento que sera avaliado
    path(
        'avaliar/<int:id>/',
        views.avaliar_servico,
        name='avaliar_servico'
    ),
]