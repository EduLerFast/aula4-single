from django.db import models

class tabela(models.Model):
    nome = models.CharField()
    cpf = models.CharField()
    rg = models.CharField()
    email = models.EmailField()
    telefone = models.CharField()
    endereco = models.CharField()
    data_nascimento = models.DateTimeField()
    sexo = models.CharField()
    ativo = models.CharField()
    criado_em = models.CharField()
    atualizado_em = models.CharField()
