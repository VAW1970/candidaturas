# Servidor Valdir — Candidaturas a Vagas (Protótipo)

Aplicativo simples, **sem login**, para cadastrar aplicações a vagas de emprego,
com dashboard visual, lista de candidaturas, upload de currículo (DOCX/PDF) e
acesso pelo navegador do Samsung Internet (página "Servidor Valdir").

## O que entrega

- `dashboard/` — cards de resumo (total, enviadas, entrevistas, aceitas,
  rejeitadas) + gráfico de rosca por status e barras por mês (Chart.js).
- `lista/` — tabela de todas as candidaturas com filtro por status, link do
  currículo enviado para download e ações editar/excluir.
- `nova/` — cadastro de candidatura com upload de arquivo.
- `<id>/` — detalhe da vaga com download do currículo.
- Sem autenticação: basta acessar a URL no navegador.

## Stack

- Python + Django (SQLite por padrão)
- Bootstrap 5 + Bootstrap Icons (via CDN)
- Chart.js (via CDN)

## Rodar localmente

```bash
# 1. Criar e ativar ambiente virtual
python -m venv venv
source venv/bin/activate   # Linux/macOS
# venv\Scripts\activate    # Windows

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Preparar o banco
python manage.py migrate

# 4. Criar superusuário opcional (só para acessar /admin/)
python manage.py createsuperuser

# 5. Rodar acessível pela rede local (necessário para o Samsung)
python manage.py runserver 0.0.0.0:8000
```

## Acessar no Samsung (página "Servidor Valdir")

1. No PC, descubra o IP da máquina na rede Wi-Fi:
   ```bash
   hostname -I        # Linux
   ipconfig           # Windows
   ```
2. No Samsung Internet do celular, acesse:
   ```
   http://<IP-DO-PC>:8000/
   ```
   Exemplo: `http://192.168.1.45:8000/`
3. Para usar como "página" fixa, no menu do Samsung Internet escolha
   **Adicionar à tela inicial** (requer `manifest.json` servido em `/static/`).
4. Ambos (PC e Samsung) devem estar no mesmo Wi-Fi.

## Banco e arquivos

- `db.sqlite3` — banco único local.
- `media/curriculos/` — currículos enviados (DOCX/PDF).
- Backup: copie esses dois itens.

## Atenção (protótipo)

- Não há login nem controle de acesso: quem estiver na rede pode ver/editar.
- Não use em rede pública ou produza dados sensíveis sem autenticação.
- Para subir a sério, adicione login, HTTPS e backup automático.
