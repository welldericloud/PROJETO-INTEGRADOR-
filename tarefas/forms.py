from django import forms

# importa o modelo q sera usado
from .models import Avaliacao

# cria o formulario de avaliação
class AvaliacaoForm(forms.ModelForm):

# define as configurações de formulario
    class meta:
        # inforna que o formulario utilizado vai tilizar o nodelo Avaliação
        model = Avaliacao

        # define quais campos aparecerão para o cliente
        fields = ['nota', 'comentario']

        # Personaliza os campos HTML
        widgets = {
            # lista de seleção de notas
            'nota': forms.Select(
                choices=[
                    (1, '*'),
                    (2, '**'),
                    (3, '***'),
                    (4, '****'),
                    (5, '*****'),
                ]
            ),

            # cria uma area de texto para comentario
            'comentario': forms.Textarea(
                attrs={
                    'placeholder': 'Conte como foi sua experiência colega',
                    'rows': 4
                }
            )
        }