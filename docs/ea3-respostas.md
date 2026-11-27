# EA3: JSON, APIs e segurança na comunicação entre aplicações

**Aluno:** Volnei Aurélio da Silva Vieira · Programação Back-end · ADS · CESMAC

---

## Passo 1: Diferença entre bancos SQL e NoSQL

**Bancos relacionais (SQL)**, como PostgreSQL, MySQL e SQLite, guardam os dados em **tabelas** com
linhas e colunas. A estrutura (o *esquema*) é definida antes de inserir os dados: cada coluna tem um
tipo e as tabelas se ligam por chaves estrangeiras. A consulta é feita com a linguagem SQL, e as
operações seguem as propriedades **ACID** (atomicidade, consistência, isolamento e durabilidade).

**Bancos não relacionais (NoSQL)** não usam o modelo de tabelas. Existem vários tipos:
**documentos** (MongoDB, que guarda praticamente o próprio JSON), **chave-valor** (Redis),
**colunas largas** (Cassandra) e **grafos** (Neo4j). O esquema é **flexível**: dois documentos da
mesma coleção podem ter campos diferentes.

| | SQL (relacional) | NoSQL (não relacional) |
|---|---|---|
| Estrutura | Tabelas com esquema fixo | Documentos, chave-valor, colunas ou grafos, com esquema flexível |
| Relacionamentos | Chaves estrangeiras e `JOIN` | Dados aninhados ou referências feitas pela aplicação |
| Consistência | Forte (ACID) | Muitas vezes eventual, priorizando disponibilidade |
| Escalabilidade | Principalmente vertical (servidor mais forte) | Principalmente horizontal (mais servidores) |
| Relação com JSON | Precisa converter o JSON em colunas (ou usar campos JSON) | Documentos JSON são armazenados quase diretamente |

**Vantagens do SQL:** garante a integridade dos dados (chaves, restrições e transações ACID); a
linguagem SQL é padronizada e muito poderosa para consultas e relatórios complexos; é uma tecnologia
madura, com muita documentação e profissionais no mercado.
**Desvantagens do SQL:** mudar a estrutura exige migrações; escalar horizontalmente é mais difícil;
dados muito variados ou hierárquicos não se encaixam bem em tabelas.

**Vantagens do NoSQL:** esquema flexível, bom para dados que mudam muito; escala horizontalmente com
facilidade, atendendo grandes volumes e muitos acessos; no modelo de documentos, o JSON trocado entre
aplicações é salvo quase sem conversão, o que agiliza o desenvolvimento.
**Desvantagens do NoSQL:** consistência mais fraca em muitos casos; relacionamentos e `JOIN`s são
limitados, o que pode gerar dados duplicados; cada banco tem sua própria forma de consulta, sem um
padrão como o SQL.

**Conclusão:** não existe um melhor em tudo. Para dados estruturados e que exigem integridade, como
matrículas, pedidos e pagamentos, o SQL é a escolha natural, e é o que usei neste projeto (SQLite com
o ORM do Django). Para grandes volumes de dados variados, como logs, catálogos flexíveis ou cache, o
NoSQL costuma ser mais adequado. Muitos sistemas usam os dois ao mesmo tempo.

---

## Passo 2: JSON equivalente à tabela "Usuários"

Cada linha da tabela vira um **objeto** e a tabela inteira vira uma **lista (array)** de objetos. As
colunas viram as **chaves**. Arquivo: [`docs/usuarios.json`](usuarios.json).

```json
[
  {
    "nome": "Carlos",
    "email": "carlos@email.com"
  },
  {
    "nome": "João",
    "email": "joao@email.com"
  }
]
```

---

## Passo 3: API com Django Rest Framework

A API está no app `api` deste repositório:

| Arquivo | Papel |
|---|---|
| `api/models.py` | Modelo `Usuario` (nome, e-mail) |
| `api/migrations/0002_carrega_usuarios_iniciais.py` | Grava Carlos e João no banco |
| `api/serializers.py` | `UsuarioSerializer`: converte o modelo em JSON |
| `api/views.py` | `UsuarioListCreateView`: `GET` público e `POST` protegido por JWT |
| `api/urls.py` | Rotas `/api/usuarios/` e `/api/token/` |

Requisição e resposta:

```http
GET /api/usuarios/ HTTP/1.1
Accept: application/json

HTTP/1.1 200 OK
Content-Type: application/json

[{"nome": "Carlos", "email": "carlos@email.com"}, {"nome": "João", "email": "joao@email.com"}]
```

O teste automatizado `api/tests.py` compara a resposta da API com o arquivo `docs/usuarios.json` e
garante que os dois são idênticos.

---

## Passo 4: Fluxo de autenticação com JWT

O **JSON Web Token (JWT)** é um "crachá digital" que o servidor entrega ao usuário depois do login.
Ele tem três partes separadas por pontos, `cabeçalho.payload.assinatura`:

- **Cabeçalho:** o algoritmo usado na assinatura (por exemplo, HS256).
- **Payload:** as informações (*claims*), como o id do usuário e a data de expiração (`exp`).
- **Assinatura:** gerada com uma chave secreta que só o servidor conhece.

O cabeçalho e o payload são apenas codificados em Base64URL, **não criptografados**: qualquer pessoa
consegue lê-los. Por isso o token nunca deve levar senhas ou dados sensíveis. O que garante a
segurança é a assinatura: se alguém alterar qualquer caractere do payload, a assinatura deixa de
bater e o servidor recusa o token.

**O fluxo, passo a passo:**

1. **Login:** o cliente envia usuário e senha uma única vez para `POST /api/token/`.
2. **Emissão:** o servidor confere as credenciais e devolve dois tokens: o `access` (curto, aqui
   15 minutos) e o `refresh` (mais longo, aqui 1 dia).
3. **Uso:** a cada requisição protegida, o cliente envia o token no cabeçalho
   `Authorization: Bearer <access>`.
4. **Validação:** o servidor recalcula a assinatura e confere a expiração. Se estiver tudo certo,
   atende o pedido sem consultar sessão nenhuma, porque o próprio token prova quem é o usuário.
   Por isso o JWT é chamado de *stateless*. Se o token estiver inválido ou vencido, responde
   `401 Unauthorized`.
5. **Renovação:** quando o `access` expira, o cliente envia o `refresh` para
   `POST /api/token/refresh/` e recebe um novo `access`, sem digitar a senha de novo.
6. **Saída:** o cliente apaga os tokens. Quando o `refresh` expira, é preciso fazer login novamente.

**Boas práticas:** usar sempre HTTPS (quem intercepta o token consegue usá-lo até expirar), manter o
`access` com vida curta, guardar a chave secreta fora do código (aqui ela vem da variável de ambiente
`DJANGO_SECRET_KEY`) e não colocar dados sensíveis no payload.

**Neste projeto**, o fluxo está implementado com a biblioteca SimpleJWT:

```bash
# 1. Obter os tokens
curl -X POST http://127.0.0.1:8000/api/token/ \
     -H "Content-Type: application/json" \
     -d '{"username": "admin", "password": "sua-senha"}'

# 2. Usar o token de acesso para cadastrar um usuário (sem token: 401)
curl -X POST http://127.0.0.1:8000/api/usuarios/ \
     -H "Authorization: Bearer <access>" \
     -H "Content-Type: application/json" \
     -d '{"nome": "Ana", "email": "ana@email.com"}'

# 3. Renovar o token de acesso
curl -X POST http://127.0.0.1:8000/api/token/refresh/ \
     -H "Content-Type: application/json" \
     -d '{"refresh": "<refresh>"}'
```

---

## Referências

- DJANGO REST FRAMEWORK. *Serializers* e *Generic views*. Disponível em: https://www.django-rest-framework.org/.
- JONES, M.; BRADLEY, J.; SAKIMURA, N. *RFC 7519: JSON Web Token (JWT)*. IETF, 2015. Disponível em: https://www.rfc-editor.org/rfc/rfc7519.
- SIMPLE JWT. *Documentação oficial*. Disponível em: https://django-rest-framework-simplejwt.readthedocs.io/.
- Unidades de Aprendizagem *Serviços web em Django*, *Integrando Django com SGBD* e *Segurança em JSON*. Plataforma A (SAGAH), CESMAC, 2026.
