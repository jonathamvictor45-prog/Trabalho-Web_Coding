-- =========================================================
-- My Nassau Academy — estrutura do banco (PostgreSQL)
-- Cada CREATE TABLE é uma "planilha" do banco.
-- =========================================================

-- recomeça do zero (por isso criar_banco.py apaga os dados antigos)
DROP TABLE IF EXISTS frequencia, nota, matricula, disciplina, professor, aluno CASCADE;

CREATE TABLE aluno (
    id         INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,  -- numeração automática
    matricula  TEXT NOT NULL UNIQUE,                              -- UNIQUE: não repete
    nome       TEXT NOT NULL,
    senha_hash TEXT NOT NULL                                      -- nunca a senha pura!
);

CREATE TABLE professor (
    id         INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    usuario    TEXT NOT NULL UNIQUE,
    nome       TEXT NOT NULL,
    senha_hash TEXT NOT NULL
);

CREATE TABLE disciplina (
    id            INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome          TEXT NOT NULL,
    professor_id  INTEGER NOT NULL REFERENCES professor(id),      -- chave estrangeira
    limite_faltas INTEGER NOT NULL DEFAULT 16,
    total_aulas   INTEGER NOT NULL DEFAULT 64,
    dias_semana   INTEGER[] NOT NULL                              -- {1,3} = segunda e quarta
);

-- quem cursa o quê (relação N:N entre aluno e disciplina)
CREATE TABLE matricula (
    aluno_id          INTEGER NOT NULL REFERENCES aluno(id),
    disciplina_id     INTEGER NOT NULL REFERENCES disciplina(id),
    faltas_anteriores INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (aluno_id, disciplina_id)
);

-- tipo: 'av1', 'av2' ou 'trabalho'
CREATE TABLE nota (
    aluno_id      INTEGER NOT NULL REFERENCES aluno(id),
    disciplina_id INTEGER NOT NULL REFERENCES disciplina(id),
    tipo          TEXT NOT NULL CHECK (tipo IN ('av1', 'av2', 'trabalho')),
    valor         NUMERIC(3,1) CHECK (valor IS NULL OR (valor >= 0 AND valor <= 10)),
    PRIMARY KEY (aluno_id, disciplina_id, tipo)
);

-- uma linha por aluno por dia de aula
CREATE TABLE frequencia (
    aluno_id      INTEGER NOT NULL REFERENCES aluno(id),
    disciplina_id INTEGER NOT NULL REFERENCES disciplina(id),
    data          DATE NOT NULL,
    presente      BOOLEAN NOT NULL,
    PRIMARY KEY (aluno_id, disciplina_id, data)
);
