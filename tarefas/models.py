from django.db import models
# importa os validadores para limitar a nota de avaliações
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.


# modelo responsavel pelo agendamento de serviço
class Agendamento(models.Model):
    # define os quatro estagios disponiveis para serviços
    STATUS_CHOICES = [
        ('Pendente', 'Pendente'),
        ('Confirmado', 'Confirmado'),
        ('Concluído', 'Concluído'),
        ('Cancelado', 'Cancelado')
    ]

    # armazena o nome do cliente que solicitou o serviço
    cliente = models.CharField(max_length=100)

    # armazena o prestador responsavel pelo serviço
    prestador = models.CharField(max_length=100)

    # armazena o nome ou a descrição do serviço solicitado
    servico = models.CharField(max_length=150)

    # armazena a data e a hora do agendamento
    data = models.DateTimeField()

    # define o status do serviço atual
    # o status inicial sera pendente
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pendente'
    )

    # define como o agendamento serra exibido en textos
    def __str__(self):
        return self.servico

# modelo responsavel pela avaliação de serviços
class Avalicao(models.Model):

# relaciona a avaliação a um agendamento
# OneToOneField permite apenas uma avaliação por agendamento
# CASCADE exclui a avaliação caso o agendamento seja excluido

    agendamento = models.OneToOneField(
        Agendamento,
        on_delete=models.CASCADE
    )

# armazena a nota atribuida pelo cliente
# os validadores limitae entre 0 e 1  
    nota = models.IntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

# armazena o comentario escrito pelo cliente
# blank=true pernite que o conetario fique vazio
    comentario = models.TextField(blank=True)

# registra automaticanebte a data de criação da avaliação
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Avaliação: {self.nota} estrelas"