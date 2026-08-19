from django.db import models
# models.py
class Produto(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=100) # Adicione esta linha
    
    def __str__(self):
        return self.nome

# Create your models here.
