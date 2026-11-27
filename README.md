# Programação Back-end com Django

Projeto desenvolvido nas Experiências de Aprendizagem da disciplina **Programação Back-end**
do curso de Análise e Desenvolvimento de Sistemas (CESMAC).

**Aluno:** Volnei Aurélio da Silva Vieira

## EA1: Sistema escolar com Django e Django Admin

Sistema para uma instituição de ensino manter o cadastro de alunos e cursos.

| Requisito | Onde está |
|---|---|
| Modelo `Aluno` (nome, sobrenome, e-mail) | `escola/models.py` |
| Modelo `Curso` (título, descrição) | `escola/models.py` |
| Aluno matriculado em muitos cursos (`ManyToManyField`) | `Aluno.cursos` |
| Cadastro no Django Admin | `escola/admin.py` |
| URL, view e template dos alunos | `/alunos/`: `escola/urls.py`, `escola/views.py`, `escola/templates/escola/aluno_list.html` |
| URL, view e template dos cursos | `/cursos/`: `escola/urls.py`, `escola/views.py`, `escola/templates/escola/curso_list.html` |

## EA2: Modelos, templates, formulários e views

Cadastro de produtos pelo próprio sistema, sem depender do Django Admin.

| Passo | Requisito | Onde está |
|---|---|---|
| 1 | Modelo `Produto` (nome, descrição, preço, validade) | `produtos/models.py` |
| 2 | Template geral `base.html` com o bloco `content` | `templates/base.html` |
| 3 | Formulário `ProdutoForm` (ModelForm) | `produtos/forms.py` |
| 4 | View `produto_new(request)` que grava no banco | `produtos/views.py` → `/produtos/novo/` |

Decisões de implementação:

- `preco` usa `DecimalField` (evita erros de arredondamento do `float` com dinheiro) e aceita apenas valores a partir de R$ 0,01.
- `ProdutoForm` não aceita validade no passado (`clean_validade`).
- `produto_new` segue o padrão *Post/Redirect/Get*: após salvar, redireciona para a lista de produtos e mostra uma mensagem de sucesso.
- Os templates da EA1 passaram a herdar de `base.html`, então todo o sistema compartilha o mesmo layout e menu.

## EA3: JSON, API com Django Rest Framework e JWT

As respostas escritas (Passos 1, 2 e 4) estão em **[docs/ea3-respostas.md](docs/ea3-respostas.md)**.

| Passo | Requisito | Onde está |
|---|---|---|
| 1 | Diferença entre SQL e NoSQL, com vantagens e desvantagens | `docs/ea3-respostas.md` |
| 2 | JSON equivalente à tabela "Usuários" | `docs/usuarios.json` |
| 3 | API com Django Rest Framework que retorna esses dados | `api/` → `GET /api/usuarios/` |
| 4 | Fluxo de autenticação com JWT | `docs/ea3-respostas.md` e rotas `/api/token/` |

| Método e rota | Acesso | Descrição |
|---|---|---|
| `GET /api/usuarios/` | Público | Lista os usuários em JSON |
| `POST /api/usuarios/` | Token JWT | Cadastra um usuário |
| `POST /api/token/` | Público | Recebe usuário e senha e devolve os tokens `access` e `refresh` |
| `POST /api/token/refresh/` | Público | Troca o `refresh` por um novo `access` |
| `POST /api/token/verify/` | Público | Verifica se um token é válido |

Carlos e João já entram no banco pela migração `api/0002_carrega_usuarios_iniciais`, ao rodar `migrate`.

## Como executar

```bash
git clone https://github.com/volneiaureliodev/programacao-backend-django.git
cd programacao-backend-django

python -m venv .venv
# Windows: .venv\Scripts\activate | Linux/macOS: source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate                   # cria o banco e cadastra os dados de exemplo
python manage.py createsuperuser           # acesso ao Django Admin e login JWT
python manage.py runserver
```

| Página | Endereço |
|---|---|
| Alunos | http://127.0.0.1:8000/alunos/ |
| Cursos | http://127.0.0.1:8000/cursos/ |
| Produtos | http://127.0.0.1:8000/produtos/ |
| Novo produto | http://127.0.0.1:8000/produtos/novo/ |
| API de usuários | http://127.0.0.1:8000/api/usuarios/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

### Dados de exemplo

O `migrate` já deixa o sistema com dados para avaliação, por meio de migrações de dados:

| O quê | Quantidade | Migração |
|---|---|---|
| Cursos | 6 | `escola/0002_dados_exemplo` |
| Alunos (matriculados em 1 a 3 cursos) | 6 | `escola/0002_dados_exemplo` |
| Produtos da instituição | 3 | `produtos/0002_dados_exemplo` |
| Usuários da API (Carlos e João) | 2 | `api/0002_carrega_usuarios_iniciais` |

## Testes

```bash
python manage.py test
```

## Telas da EA1

| Lista de alunos (`/alunos/`) | Lista de cursos (`/cursos/`) |
|---|---|
| ![Alunos](docs/prints/ea1/ea1-alunos.png) | ![Cursos](docs/prints/ea1/ea1-cursos.png) |

| Django Admin: alunos | Django Admin: matrícula em cursos |
|---|---|
| ![Admin alunos](docs/prints/ea1/ea1-admin-alunos.png) | ![Admin aluno](docs/prints/ea1/ea1-admin-curso.png) |

## Telas da EA2

| Formulário `ProdutoForm` (`/produtos/novo/`) | Produto gravado no banco |
|---|---|
| ![Formulário](docs/prints/ea2/ea2-formulario.png) | ![Produto salvo](docs/prints/ea2/ea2-produto-salvo.png) |

| Validação do formulário | Páginas da EA1 herdando `base.html` |
|---|---|
| ![Validação](docs/prints/ea2/ea2-validacao.png) | ![Herança](docs/prints/ea2/ea2-heranca-alunos.png) |

## Telas da EA3

| API no navegador (`/api/usuarios/`) |
|---|
| ![API](docs/prints/ea3/ea3-api-usuarios.png) |

| Fluxo JWT: sem token (401), login e com token (201) |
|---|
| ![JWT](docs/prints/ea3/ea3-jwt-terminal.png) |

## Tecnologias

Python 3 · Django 5.2 (LTS) · Django Rest Framework · SimpleJWT · SQLite · Bootstrap 5
