from django.contrib import admin
from .models import Vaga


@admin.register(Vaga)
class VagaAdmin(admin.ModelAdmin):
    list_display = ['empresa', 'cargo', 'status', 'data_candidatura', 'nota']
    list_filter = ['status', 'data_candidatura']
    search_fields = ['empresa', 'cargo']
