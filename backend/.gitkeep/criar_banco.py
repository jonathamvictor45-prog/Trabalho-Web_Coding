"""
Cria o banco "nassau" (se não existir), as tabelas e dados FALSOS de exemplo
(5 professores, 15 alunos, 5 disciplinas, notas e chamadas do semestre).
Você NÃO precisa abrir o pgAdmin: é só rodar

    python criar_banco.py

Na primeira vez ele pergunta a senha do seu PostgreSQL e guarda no config.py.
(Se rodar de novo, apaga as tabelas e recria tudo do zero.)
"""
import getpass
import os
import random
import re
from datetime import date, timedelta
from urllib.parse import quote

import psycopg
from psycopg import sql
from psycopg.conninfo import conninfo_to_dict, make_conninfo
from werkzeug.security import generate_password_hash

from config import DATABASE_URL

PASTA = os.path.dirname(os.path.abspath(__file__))
CAMINHO_CONFIG = os.path.join(PASTA, "config.py")
url = DATABASE_URL


def erro_conexao(erro):
    raise SystemExit(
        "\nNão consegui conectar ao PostgreSQL.\n"
        "Confira: 1) o PostgreSQL está instalado e ligado?  2) a porta é 5432?\n"
        f"Detalhe: {erro}"
    )


def senha_errada(erro):
    texto = str(erro).lower()
    return (
        getattr(erro, "sqlstate", None) == "28P01"
        or "password" in texto
        or "autentica" in texto
        or "senha" in texto
    )


def conecta_no_servidor(url_teste):
    """Testa a conexão (no banco padrão 'postgres'). Levanta erro se falhar."""
    psycopg.connect(make_conninfo(url_teste, dbname="postgres")).close()


def guardar_senha_no_config(senha):
    """Escreve a senha certa no config.py (só depois de testar que funciona)."""
    with open(CAMINHO_CONFIG, encoding="utf-8") as f:
        texto = f.read()
    texto = re.sub(
        r"postgresql://postgres:[^@\"]*@",
        lambda _: "postgresql://postgres:" + quote(senha, safe="") + "@",
        texto,
        count=1,
    )
    with open(CAMINHO_CONFIG, "w", encoding="utf-8") as f:
        f.write(texto)


# 0) testa a senha que já está no config.py; se não servir, pergunta
precisa_perguntar = "postgres:SENHA@" in url
if not precisa_perguntar:
    try:
        conecta_no_servidor(url)
    except psycopg.OperationalError as erro:
        if senha_errada(erro):
            print("A senha salva no config.py não funcionou.")
            precisa_perguntar = True
        else:
            erro_conexao(erro)

if precisa_perguntar and "DATABASE_URL" not in os.environ:
    for tentativa in range(1, 4):
        senha = getpass.getpass(
            "Senha do usuário 'postgres' do seu PostgreSQL (nada aparece ao digitar): "
        )
        url_teste = re.sub(
            r"postgresql://postgres:[^@]*@",
            lambda _: "postgresql://postgres:" + quote(senha, safe="") + "@",
            url,
            count=1,
        )
        try:
            conecta_no_servidor(url_teste)
        except psycopg.OperationalError as erro:
            if senha_errada(erro):
                print(f"Senha incorreta (tentativa {tentativa} de 3).")
                continue
            erro_conexao(erro)
        url = url_teste
        guardar_senha_no_config(senha)
        print("Senha correta! Salvei no config.py.")
        break
    else:
        raise SystemExit(
            "\nErrou a senha 3 vezes. É a senha que você criou ao instalar o PostgreSQL.\n"
            "Rode o iniciar.bat de novo e tente outra vez."
        )

dados = conninfo_to_dict(url)
nome_banco = dados.get("dbname", "nassau")


# 1) cria o banco "nassau" se ainda não existir (conectando no banco padrão "postgres")
try:
    with psycopg.connect(make_conninfo(url, dbname="postgres"), autocommit=True) as admin:
        existe = admin.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s", (nome_banco,)
        ).fetchone()
        if not existe:
            admin.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(nome_banco)))
            print(f"Banco '{nome_banco}' criado.")
except psycopg.OperationalError as erro:
    erro_conexao(erro)

try:
    con = psycopg.connect(url)
except psycopg.OperationalError as erro:
    erro_conexao(erro)

# ---------------------------------------------------------------
# DADOS FALSOS (pode trocar nomes à vontade e rodar o script de novo)
# ---------------------------------------------------------------
PROFESSORES = [
    # (usuario, nome)
    ("prof1", "Prof. Ricardo Menezes"),
    ("prof2", "Profa. Helena Duarte"),
    ("prof3", "Prof. Marcelo Tavares"),
    ("prof4", "Profa. Vitória Freire"),
    ("prof5", "Prof. Ronaldo Peixoto"),
]

# (nome, índice do professor, dias de aula: 0=domingo ... 6=sábado)
DISCIPLINAS = [
    ("Front-End Web",           0, [1, 3]),
    ("Banco de Dados",          4, [2, 4]),
    ("Engenharia de Software",  2, [1, 4]),
    ("Programação em Python",   3, [2, 5]),
    ("Matemática Aplicada",     1, [3, 5]),
]

ALUNOS = [
    "Ana Beatriz Lima", "Bruno Henrique Costa", "Camila Rocha", "Diego Santos",
    "Eduarda Martins", "Felipe Albuquerque", "Gabriela Ferreira", "Heitor Nogueira",
    "Isabela Cardoso", "João Pedro Barbosa", "Karina Azevedo", "Lucas Monteiro",
    "Mariana Teixeira", "Nicolas Ribeiro", "Olívia Carvalho",
]

INICIO_SEMESTRE = date(2026, 8, 3)
LIMITE_FALTAS = 16
TOTAL_AULAS = 64

rnd = random.Random(2026)   # semente fixa: sempre gera os mesmos dados

with con, con.cursor() as cur:
    # 1) cria as tabelas a partir do schema.sql
    with open(os.path.join(PASTA, "schema.sql"), encoding="utf-8") as f:
        cur.execute(f.read())

    SENHA = generate_password_hash("123456")  # todos usam 123456 nos testes

    # 2) professores
    cur.executemany(
        "INSERT INTO professor (usuario, nome, senha_hash) VALUES (%s, %s, %s)",
        [(u, n, SENHA) for u, n in PROFESSORES],
    )

    # 3) alunos (matrículas 2026001, 2026002, ...)
    cur.executemany(
        "INSERT INTO aluno (matricula, nome, senha_hash) VALUES (%s, %s, %s)",
        [(f"2026{i:03d}", nome, SENHA) for i, nome in enumerate(ALUNOS, start=1)],
    )

    # 4) disciplinas (ids 1..5, na ordem da lista acima)
    for nome, i_prof, dias in DISCIPLINAS:
        cur.execute(
            """INSERT INTO disciplina (nome, professor_id, limite_faltas, total_aulas, dias_semana)
               VALUES (%s, %s, %s, %s, %s)""",
            (nome, i_prof + 1, LIMITE_FALTAS, TOTAL_AULAS, dias),
        )

    # 5) personalidade de cada aluno: nível de nota e chance de faltar
    #    (assim uns são ótimos, outros regulares, e 2 alunos ficam no limite de faltas)
    perfis = []
    for i in range(len(ALUNOS)):
        perfis.append({
            "nivel": rnd.choice([5.0, 6.0, 7.0, 7.5, 8.0, 8.5, 9.0]),
            "chance_falta": 0.04,
        })
    perfis[3]["chance_falta"] = 0.28    # Diego: muitas faltas
    perfis[10]["chance_falta"] = 0.24   # Karina: muitas faltas

    def nota_perto(nivel):
        return round(min(10, max(0, rnd.gauss(nivel, 1.0))) * 2) / 2   # de 0,5 em 0,5

    ontem = date.today() - timedelta(days=1)

    for d_id, (nome, i_prof, dias) in enumerate(DISCIPLINAS, start=1):
        # dias de aula já passados neste semestre
        aulas = []
        dia = INICIO_SEMESTRE
        while dia <= ontem:
            if dia.isoweekday() % 7 in dias:
                aulas.append(dia)
            dia += timedelta(days=1)

        for a_id, perfil in enumerate(perfis, start=1):
            cur.execute(
                "INSERT INTO matricula (aluno_id, disciplina_id, faltas_anteriores) VALUES (%s, %s, 0)",
                (a_id, d_id),
            )
            # notas: AV1 e AV2 quase sempre lançadas; trabalho às vezes ainda em branco
            notas = {
                "av1": nota_perto(perfil["nivel"]),
                "av2": nota_perto(perfil["nivel"]) if rnd.random() < 0.8 else None,
                "trabalho": nota_perto(perfil["nivel"] + 0.5) if rnd.random() < 0.7 else None,
            }
            for tipo, valor in notas.items():
                cur.execute(
                    "INSERT INTO nota (aluno_id, disciplina_id, tipo, valor) VALUES (%s, %s, %s, %s)",
                    (a_id, d_id, tipo, valor),
                )
            # chamadas do semestre
            cur.executemany(
                "INSERT INTO frequencia (aluno_id, disciplina_id, data, presente) VALUES (%s, %s, %s, %s)",
                [(a_id, d_id, aula, rnd.random() >= perfil["chance_falta"]) for aula in aulas],
            )

con.close()
print("Banco pronto!")
print("Professores: usuario prof1 ... prof5  /  senha 123456")
print("Alunos: matriculas 2026001 ... 2026015  /  senha 123456")
