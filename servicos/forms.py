from django import forms

from .models import CategoriaServico, PerfilPrestador


class BuscaPrestadorForm(forms.Form):
    q = forms.CharField(
        required=False,
        label="Buscar",
        widget=forms.TextInput(
            attrs={"placeholder": "Nome, serviço ou especialidade", "class": "form-control"}
        ),
    )
    categoria = forms.ModelChoiceField(
        queryset=CategoriaServico.objects.all(),
        required=False,
        empty_label="Todas as categorias",
        widget=forms.Select(attrs={"class": "form-select"}),
    )
    bairro = forms.CharField(
        required=False,
        label="Bairro",
        widget=forms.TextInput(attrs={"placeholder": "Bairro", "class": "form-control"}),
    )


class PerfilPrestadorForm(forms.ModelForm):
    class Meta:
        model = PerfilPrestador
        fields = ["categoria", "descricao", "especialidades", "valor_medio", "bairros_atendidos", "ativo"]
        labels = {"ativo": "Mostrar meu perfil na vitrine"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for nome, campo in self.fields.items():
            classe = {"categoria": "form-select", "ativo": "form-check-input"}.get(nome, "form-control")
            campo.widget.attrs["class"] = classe