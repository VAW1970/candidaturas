from django.db import models


class Vaga(models.Model):
    STATUS = [
        ('enviada', 'Enviada'),
        ('entrevista', 'Entrevista'),
        ('aceita', 'Aceita'),
        ('rejeitada', 'Rejeitada'),
        ('desistiu', 'Desistiu'),
    ]

    empresa = models.CharField('Empresa', max_length=200)
    cargo = models.CharField('Cargo', max_length=200)
    link = models.URLField('Link da vaga', blank=True, help_text='Ex: https://empresa.com/vagas/123')
    status = models.CharField('Status', max_length=20, choices=STATUS, default='enviada')
    data_candidatura = models.DateField('Data da candidatura', auto_now_add=True)
    nota = models.PositiveSmallIntegerField(
        'Nota (0-10)', null=True, blank=True, help_text='Avaliação própria da candidatura'
    )
    observacoes = models.TextField('Observações', blank=True)
    curriculo = models.FileField(
        'Currículo enviado', upload_to='curriculos/', blank=True, null=True,
        help_text='DOCX ou PDF do currículo anexado à vaga'
    )
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        verbose_name = 'Candidatura'
        verbose_name_plural = 'Candidaturas'
        ordering = ['-data_candidatura', '-criado_em']

    def __str__(self):
        return f'{self.empresa} — {self.cargo}'

    @property
    def status_label(self):
        return dict(self.STATUS).get(self.status, self.status)

    @property
    def tem_curriculo(self):
        return bool(self.curriculo)
