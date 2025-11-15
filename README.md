# Catálogo de Filmes Estilo Netflix - Projeto Django

Uma aplicação web construída com Django que exibe um catálogo de filmes com interface de tema escuro inspirada na Netflix. A aplicação integra com a API OMDB (Open Movie Database) para buscar informações e avaliações de filmes.

## Índice

- [Funcionalidades](#funcionalidades)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação e Configuração](#instalação-e-configuração)
- [Executando a Aplicação](#executando-a-aplicação)
- [Arquitetura do Projeto](#arquitetura-do-projeto)
- [Componentes Principais](#componentes-principais)
- [Integração com API](#integração-com-api)
- [Autenticação](#autenticação)
- [Uso](#uso)

## Funcionalidades

- **Autenticação de Usuário**: Funcionalidade de login/logout usando o sistema de autenticação integrado do Django
- **Catálogo de Filmes**: Exibição de 19 filmes populares pré-configurados em layout de grade
- **Detalhes do Filme**: Visualização detalhada de cada filme com informações completas
- **Integração com API OMDB**: Busca de dados de filmes em tempo real do Open Movie Database
- **Persistência em Banco de Dados**: Filmes e avaliações armazenados em banco de dados SQLite
- **Design Responsivo**: Interface de tema escuro inspirada na Netflix com efeitos de hover
- **Sistema de Avaliações**: Suporte para múltiplas avaliações por filme (IMDB, Rotten Tomatoes, Metacritic, etc.)

## Tecnologias Utilizadas

- **Framework Backend**: Django 5.2.8
- **Banco de Dados**: SQLite3
- **API Externa**: OMDB API (Open Movie Database)
- **Bibliotecas Python**: 
  - `django` - Framework web
  - `requests` - Biblioteca HTTP para chamadas de API

## Estrutura do Projeto

```
backend_django/
├── manage.py                 # Script de gerenciamento do Django
├── db.sqlite3                # Arquivo de banco de dados SQLite
├── requirements.txt          # Dependências Python
├── README.md                 # Este arquivo
│
├── netflix/                  # Aplicação principal
│   ├── __init__.py
│   ├── admin.py             # Configuração do admin do Django
│   ├── apps.py              # Configuração da aplicação
│   ├── models.py            # Modelos de banco de dados (Movie, Rating)
│   ├── views.py             # Funções de visualização
│   ├── urls.py              # Roteamento de URLs
│   ├── tests.py            # Testes unitários
│   └── templates/           # Templates HTML
│       ├── home.html        # Página do catálogo de filmes
│       ├── detalhes.html    # Página de detalhes do filme
│       └── login.html       # Página de login
│
└── setup/                   # Configurações do projeto Django
    ├── __init__.py
    ├── settings.py          # Configurações do projeto
    ├── urls.py              # Configuração de URLs raiz
    ├── wsgi.py              # Configuração WSGI
    └── asgi.py              # Configuração ASGI
```

## Instalação e Configuração

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo 1: Clonar ou Navegar para o Diretório do Projeto

```bash
cd backend_django
```

### Passo 2: Criar Ambiente Virtual (Recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Passo 3: Instalar Dependências

```bash
pip install -r requirements.txt
```

Isso instalará:
- Django 5.2.8
- Biblioteca requests

### Passo 4: Executar Migrações do Banco de Dados

```bash
python manage.py makemigrations
python manage.py migrate
```

Isso cria as tabelas do banco de dados para os modelos `Movie` e `Rating`.

### Passo 5: Criar Superusuário (Opcional - para Acesso ao Admin)

```bash
python manage.py createsuperuser
```

Siga as instruções para criar um usuário administrador. Isso permite acessar o painel de administração do Django em `/admin/`.

## Executando a Aplicação

### Iniciar o Servidor de Desenvolvimento

```bash
python manage.py runserver
```

A aplicação estará disponível em: **http://127.0.0.1:8000/**

### Pontos de Acesso

- **Página Inicial**: http://127.0.0.1:8000/ (requer login)
- **Página de Login**: http://127.0.0.1:8000/accounts/login/
- **Painel Admin**: http://127.0.0.1:8000/admin/ (requer superusuário)
- **Detalhes do Filme**: http://127.0.0.1:8000/filme/<imdb_id>/

## Arquitetura do Projeto

### Padrão MVT

O projeto segue o padrão MVT (Model-View-Template) do Django:

- **Models** (`models.py`): Define a estrutura do banco de dados
- **Views** (`views.py`): Gerencia a lógica de negócio e requisições HTTP
- **Templates** (`templates/`): Renderiza respostas HTML
- **URLs** (`urls.py`): Roteia requisições para as visualizações apropriadas

### Fluxo de Requisição

1. Usuário faz uma requisição → Roteamento de URL (`urls.py`)
2. Requisição tratada pela função de visualização (`views.py`)
3. Visualização interage com modelos (`models.py`) e/ou API externa
4. Visualização renderiza template (`templates/*.html`)
5. Resposta HTML enviada ao usuário

## Componentes Principais

### Models (`netflix/models.py`)

#### Modelo Movie

Armazena informações abrangentes do filme:

- Informações básicas: `title`, `year`, `rated`, `released`, `runtime`
- Informações criativas: `genre`, `director`, `writer`, `actors`, `plot`
- Informações técnicas: `language`, `country`, `awards`
- Mídia: `poster` (URL)
- Avaliações: `metascore`, `imdb_rating`, `imdb_votes`
- Identificadores: `imdb_id` (único)
- Adicionais: `type`, `dvd`, `box_office`, `production`, `website`

#### Modelo Rating

Armazena avaliações de diferentes fontes:

- `source`: Fonte da avaliação (ex.: "Internet Movie Database", "Rotten Tomatoes")
- `value`: Valor da avaliação (ex.: "8.5/10", "95%")
- Relacionamento: Many-to-One com Movie (um filme pode ter múltiplas avaliações)

### Views (`netflix/views.py`)

#### `home(request)`

- **Decorador**: `@login_required` - Requer autenticação do usuário
- **Funcionalidade**:
  - Itera através de uma lista pré-definida de 19 IDs do IMDB
  - Busca dados do filme da API OMDB para cada filme
  - Cria ou atualiza registros de filmes no banco de dados
  - Salva avaliações da resposta da API
  - Renderiza a página inicial com todos os filmes

#### `detalhes_filme(request, imdb_id)`

- **Funcionalidade**:
  - Busca informações detalhadas do filme da API OMDB
  - Tenta recuperar avaliações salvas do banco de dados
  - Renderiza a página detalhada do filme com informações completas

### Roteamento de URLs

#### URLs Raiz (`setup/urls.py`)

- `/admin/` - Painel de administração do Django
- `/accounts/login/` - Login do usuário
- `/logout/` - Logout do usuário
- `/` - Inclui URLs do app netflix

#### URLs do App (`netflix/urls.py`)

- `/` - Página inicial (catálogo de filmes)
- `/filme/<imdb_id>/` - Página de detalhes do filme
- `/logout/` - Redirecionamento de logout

### Templates

#### `home.html`

- Exibe filmes em um layout de grade responsivo
- Mostra poster, título e ano do filme
- Botão "Ver detalhes" que leva à página de detalhes
- Tema escuro com efeitos de hover

#### `detalhes.html`

- Exibição completa de informações do filme
- Imagem grande do poster
- Todos os metadados do filme (diretor, gênero, atores, enredo, etc.)
- Seção de avaliações (se disponível)
- Botão de voltar para retornar ao catálogo

#### `login.html`

- Formulário de autenticação do usuário
- Campos de usuário e senha
- Link de recuperação de senha
- Estilo inspirado na Netflix

## Integração com API

### API OMDB

A aplicação usa a **API Open Movie Database (OMDB)** para buscar dados de filmes.

**Endpoint da API**: `http://www.omdbapi.com/`

**Parâmetros**:
- `apikey`: Chave da API (atualmente: `bd8a882`)
- `i`: ID do IMDB do filme

**Exemplo de Requisição**:
```
http://www.omdbapi.com/?apikey=bd8a882&i=tt0848228
```

**Resposta**: Objeto JSON contendo:
- Metadados do filme (título, ano, diretor, enredo, etc.)
- Array de avaliações com múltiplas fontes (IMDB, Rotten Tomatoes, Metacritic)

**Filmes Pré-configurados** (19 filmes):
- The Avengers, Interstellar, The Matrix, Inception
- Avengers: Endgame, Star Wars: The Force Awakens
- Avengers: Infinity War, The Batman, Avatar
- Avatar: The Way of Water, The Dark Knight
- E mais...

## Autenticação

### Sistema de Autenticação do Django

O projeto usa o framework de autenticação integrado do Django:

- **Login Obrigatório**: Página inicial requer login do usuário
- **URL de Login**: `/accounts/login/`
- **Redirecionamento Após Login**: `/` (página inicial)
- **Redirecionamento Após Logout**: `/accounts/login/`

### Criando Usuários

#### Via Admin do Django

1. Acesse `/admin/`
2. Navegue até "Users"
3. Adicione novo usuário

#### Via Shell do Django

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import User
user = User.objects.create_user('username', 'email@example.com', 'password')
```

## Uso

### Configuração Inicial

1. **Instalar dependências**: `pip install -r requirements.txt`
2. **Executar migrações**: `python manage.py migrate`
3. **Criar superusuário**: `python manage.py createsuperuser`
4. **Iniciar servidor**: `python manage.py runserver`

### Usando a Aplicação

1. **Acessar a aplicação**: Navegue para http://127.0.0.1:8000/
2. **Login**: Você será redirecionado para a página de login se não estiver autenticado
3. **Navegar pelos Filmes**: Visualize o catálogo de 19 filmes na página inicial
4. **Ver Detalhes**: Clique em "Ver detalhes" em qualquer card de filme
5. **Logout**: Use a funcionalidade de logout quando terminar

### Painel Admin

Acesse o admin do Django em `/admin/` para:
- Visualizar e gerenciar filmes
- Visualizar e gerenciar avaliações
- Gerenciar usuários
- Acessar registros do banco de dados

## Configuração

### Settings (`setup/settings.py`)

Configurações principais:
- **Banco de Dados**: SQLite3 (`db.sqlite3`)
- **Modo Debug**: `True` (desenvolvimento)
- **URLs de Login**: Configuradas para redirecionamentos de autenticação
- **Apps Instalados**: Inclui app `netflix` e padrões do Django

### Chave da API

A chave da API OMDB está atualmente codificada em `netflix/views.py`. Para produção, considere:
- Mover para variáveis de ambiente
- Usar configurações do Django
- Armazenar em arquivo `.env` (com `python-decouple` ou `django-environ`)

## Funcionalidades Principais Explicadas

### Persistência em Banco de Dados

- Filmes são armazenados no banco de dados para evitar chamadas repetidas à API
- Avaliações são salvas e associadas aos filmes
- `get_or_create()` garante que não haja filmes duplicados

### Dados em Tempo Real

- A página de detalhes do filme busca dados atualizados da API
- Garante informações sempre atualizadas

### Experiência do Usuário

- Tema escuro para visualização confortável
- Layout de grade responsivo
- Efeitos de hover suaves
- Navegação clara

## Notas

- A aplicação usa SQLite por simplicidade (adequado para desenvolvimento)
- Para produção, considere PostgreSQL ou MySQL
- A chave da API deve ser protegida em variáveis de ambiente
- O modo debug deve ser definido como `False` em produção
- Adicione `ALLOWED_HOSTS` para implantação em produção

## Solução de Problemas

### Problemas Comuns

**Problema**: "No module named 'requests'"

- **Solução**: Execute `pip install -r requirements.txt`

**Problema**: "Table doesn't exist"

- **Solução**: Execute `python manage.py migrate`

**Problema**: "API Error" ou sem dados de filmes

- **Solução**: Verifique a conexão com a internet e a validade da chave da API

**Problema**: Não consegue fazer login

- **Solução**: Crie um usuário via painel admin ou shell

## Recursos Adicionais

- [Documentação do Django](https://docs.djangoproject.com/)
- [Documentação da API OMDB](http://www.omdbapi.com/)
- [Autenticação do Django](https://docs.djangoproject.com/en/5.2/topics/auth/)

---

**Desenvolvido para a Disciplina de Frameworks Back-End - 2025.2**
