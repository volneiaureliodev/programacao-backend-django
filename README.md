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

## Como executar

```bash
git clone https://github.com/volneiaureliodev/programacao-backend-django.git
cd programacao-backend-django

python -m venv .venv
# Windows: .venv\Scripts\activate | Linux/macOS: source .venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata escola_exemplo   # dados de exemplo (opcional)
python manage.py createsuperuser           # acesso ao Django Admin
python manage.py runserver
```

| Página | Endereço |
|---|---|
| Alunos | http://127.0.0.1:8000/alunos/ |
| Cursos | http://127.0.0.1:8000/cursos/ |
| Django Admin | http://127.0.0.1:8000/admin/ |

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
