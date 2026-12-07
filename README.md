# My Nassau Academy

Sistema web de **gestão acadêmica** (Tema 1 do trabalho de Programação Web Coding): o aluno consulta notas, média e faltas; o professor lança notas, faz a chamada e gerencia os alunos da turma (CRUD).

Repositório: https://github.com/jonathamvictor45-prog/Trabalho-Noemi

## Equipe

**Líder:** Jonathan Victor Batista de Jesus

| Integrante | Matrícula |
|---|---|
| Jonathan Victor Batista de Jesus (líder) | 01901789 |
| Paulo Henrique Giancola | 01900441 |
| Clovis Lorena Cavalcanti Pedroso Neto | 01931025 |
| Elysson Vitor dos Santos Silva | 01901424 |
| Maxwel Nobre Martins | 01899440 |
| Luan Antônio Rios Gouveia | 01896801 |
| Thiago Antonio Castro Monteiro | 01881804 |
| Henrique Ribeiro da Silva | 01875485 |

Disciplina: Programação Web Coding · Prof.ª Noemi Honorato · UNINASSAU

## Funcionalidades

- Login de aluno (matrícula) e professor (usuário), com senha em hash e token de 8 horas
- **Aluno:** disciplinas, notas por avaliação, média ponderada (pesos 4, 4 e 2), faltas, limite e histórico
- **Professor:** lançamento de notas (0 a 10), chamada por dia de aula e busca de alunos
- **CRUD de alunos da turma:** cadastrar, listar, editar o nome e excluir (com confirmação)
- Validações no navegador e na API; layout responsivo

## Acessibilidade (WCAG 2.2)

Texto principal acima de 16 px, contraste ajustado, rótulos (`label`) em todos os campos, navegação por teclado com foco visível, link "Pular para o conteúdo", títulos em ordem, mensagens de erro e sucesso com texto (e não só cor), `alt` em imagens, tabelas com `caption` e `th scope`, e animações desativadas quando o usuário pede movimento reduzido. Detalhes na documentação em PDF.

## Tecnologias

HTML5, CSS3, JavaScript, Python 3 (Flask), PostgreSQL e GitHub.

## Estrutura

```
├── backend/          # API Flask, criar_banco.py, schema.sql, config.example.py
├── *.html, *.css, *.js, brasao.svg   # telas do site
├── docs/             # documentação em PDF e arquivos LaTeX (Overleaf)
├── prints/           # capturas de tela
├── slides/           # apresentação
├── iniciar.bat       # roda tudo com dois cliques (Windows)
└── fluxograma.svg
```

## Como executar

1. Instale o **PostgreSQL** (anote a senha do usuário `postgres`, porta 5432) e o **Python** (marque "Add Python to PATH").
2. Dê dois cliques em `iniciar.bat`. Na primeira vez ele instala as dependências, cria o `backend/config.py` a partir do `config.example.py`, pede a senha do PostgreSQL e cria o banco com dados de exemplo.
3. O site abre em http://127.0.0.1:5000

Manualmente: `cd backend`, `pip install -r requirements.txt`, `python criar_banco.py` e `python app.py`.

## Logins de teste (senha `123456`)

- Aluno: matrículas `2026001` a `2026015`
- Professor: usuários `prof1` a `prof5`

## Rotas do CRUD de alunos

| Operação | Rota |
|---|---|
| Criar | `POST /api/professor/turmas/<id>/alunos` |
| Ler | `GET /api/professor/turmas/<id>/alunos` |
| Atualizar | `PUT /api/professor/turmas/<id>/alunos/<matrícula>` |
| Excluir | `DELETE /api/professor/turmas/<id>/alunos/<matrícula>` |

## Histórico de commits

O histórico completo de commits da equipe está na aba **Commits** deste repositório.
