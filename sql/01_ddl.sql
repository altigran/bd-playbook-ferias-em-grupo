-- Esquema físico: férias em grupo com custo compartilhado (PostgreSQL 16)
-- Mapeamento ER -> relacional conforme os 8 passos da Aula 22.

DROP SCHEMA IF EXISTS ferias CASCADE;
CREATE SCHEMA ferias;
SET search_path = ferias;

-- Passo 1: entidades regulares -------------------------------------------
CREATE TABLE destino (
    id_destino  integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cidade      varchar(60) NOT NULL,
    pais        varchar(40) NOT NULL,
    moeda       char(3)     NOT NULL
);

CREATE TABLE viagem (
    id_viagem    integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titulo       varchar(80) NOT NULL,
    data_inicio  date        NOT NULL,
    data_fim     date        NOT NULL,
    -- Passo 4 (VAI_PARA, N:1 total): FK no lado N, NOT NULL pela participação total
    id_destino   integer     NOT NULL REFERENCES destino (id_destino),
    CONSTRAINT ck_viagem_datas CHECK (data_fim >= data_inicio)
);

CREATE TABLE participante (
    id_participante integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nome            varchar(40)  NOT NULL,
    sobrenome       varchar(60)  NOT NULL,
    email           varchar(120) NOT NULL UNIQUE,
    data_nasc       date         NOT NULL,
    -- Passo 4 (CONVIDA, 1:N recursivo): FK para a própria tabela; NULL = não foi convidado
    id_convidante   integer      REFERENCES participante (id_participante),
    CONSTRAINT ck_nao_convida_a_si CHECK (id_convidante IS NULL OR id_convidante <> id_participante)
);

-- Atributo derivado "idade": não é armazenado, é calculado numa visão
CREATE VIEW v_participante AS
SELECT p.*, date_part('year', age(current_date, p.data_nasc))::int AS idade
FROM participante p;

-- Passo 3: relacionamento 1:1 (POSSUI) -----------------------------------
-- FK no lado de participação total (ORCAMENTO) + UNIQUE para garantir o 1:1
CREATE TABLE orcamento (
    id_orcamento   integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    valor_limite   numeric(10,2) NOT NULL CHECK (valor_limite > 0),
    data_definicao date          NOT NULL,
    id_viagem      integer       NOT NULL UNIQUE REFERENCES viagem (id_viagem) ON DELETE CASCADE
);

-- Passo 2: entidade fraca ATIVIDADE (identificada por VIAGEM) -------------
-- Chave primária = chave do dono + discriminador parcial (ordem)
CREATE TABLE atividade (
    id_viagem  integer      NOT NULL REFERENCES viagem (id_viagem) ON DELETE CASCADE,
    ordem      smallint     NOT NULL CHECK (ordem > 0),
    titulo     varchar(80)  NOT NULL,
    local      varchar(80),
    data_hora  timestamp    NOT NULL,
    PRIMARY KEY (id_viagem, ordem)
);

-- Passo 6: atributos multivalorados (e composto multivalorado) -----------
CREATE TABLE destino_perfil_social (
    id_destino integer     NOT NULL REFERENCES destino (id_destino) ON DELETE CASCADE,
    rede       varchar(30) NOT NULL,
    usuario    varchar(60) NOT NULL,
    PRIMARY KEY (id_destino, rede, usuario)
);

CREATE TABLE viagem_perfil_social (
    id_viagem integer     NOT NULL REFERENCES viagem (id_viagem) ON DELETE CASCADE,
    rede      varchar(30) NOT NULL,
    usuario   varchar(60) NOT NULL,
    PRIMARY KEY (id_viagem, rede, usuario)
);

CREATE TABLE participante_telefone (
    id_participante integer     NOT NULL REFERENCES participante (id_participante) ON DELETE CASCADE,
    telefone        varchar(20) NOT NULL,
    PRIMARY KEY (id_participante, telefone)
);

CREATE TABLE participante_perfil_social (
    id_participante integer     NOT NULL REFERENCES participante (id_participante) ON DELETE CASCADE,
    rede            varchar(30) NOT NULL,
    usuario         varchar(60) NOT NULL,
    PRIMARY KEY (id_participante, rede, usuario)
);

-- Passo 8: hierarquia parcial e disjunta, uma tabela por subclasse -------
CREATE TABLE motorista (
    id_participante integer PRIMARY KEY REFERENCES participante (id_participante) ON DELETE CASCADE,
    cnh             varchar(11) NOT NULL UNIQUE,
    tipo_cnh        varchar(3)  NOT NULL CHECK (tipo_cnh IN ('A','B','AB','C','D','E'))
);

CREATE TABLE menor (
    id_participante integer PRIMARY KEY REFERENCES participante (id_participante) ON DELETE CASCADE,
    autorizacao     varchar(120) NOT NULL,
    -- Passo 4 (RESPONSAVEL_POR, 1:N): FK no lado N (MENOR), NOT NULL
    id_responsavel  integer      NOT NULL REFERENCES participante (id_participante),
    CONSTRAINT ck_responsavel_distinto CHECK (id_responsavel <> id_participante)
);

-- Disjunção MOTORISTA x MENOR: o CHECK não enxerga outra tabela, então usa-se gatilho
CREATE FUNCTION fn_disjuncao_motorista_menor() RETURNS trigger AS $$
BEGIN
    IF TG_TABLE_NAME = 'motorista'
       AND EXISTS (SELECT 1 FROM menor m WHERE m.id_participante = NEW.id_participante) THEN
        RAISE EXCEPTION 'participante % já é MENOR e não pode ser MOTORISTA', NEW.id_participante;
    ELSIF TG_TABLE_NAME = 'menor'
       AND EXISTS (SELECT 1 FROM motorista t WHERE t.id_participante = NEW.id_participante) THEN
        RAISE EXCEPTION 'participante % já é MOTORISTA e não pode ser MENOR', NEW.id_participante;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER tg_motorista_disjunto BEFORE INSERT OR UPDATE ON motorista
    FOR EACH ROW EXECUTE FUNCTION fn_disjuncao_motorista_menor();
CREATE TRIGGER tg_menor_disjunto BEFORE INSERT OR UPDATE ON menor
    FOR EACH ROW EXECUTE FUNCTION fn_disjuncao_motorista_menor();

-- Passo 5: relacionamentos M:N (tabela própria com chave composta) -------
CREATE TABLE participa (
    id_participante integer      NOT NULL REFERENCES participante (id_participante),
    id_viagem       integer      NOT NULL REFERENCES viagem (id_viagem) ON DELETE CASCADE,
    peso            numeric(4,2) NOT NULL DEFAULT 1 CHECK (peso > 0),
    PRIMARY KEY (id_participante, id_viagem)
);

CREATE TABLE organiza (
    id_participante integer NOT NULL REFERENCES participante (id_participante),
    id_viagem       integer NOT NULL REFERENCES viagem (id_viagem) ON DELETE CASCADE,
    PRIMARY KEY (id_participante, id_viagem)
);

-- Passo 8 (opção otimizada: tabela única com atributo discriminante) + Passo 4
CREATE TABLE despesa (
    id_despesa       integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    descricao        varchar(120)  NOT NULL,
    valor            numeric(10,2) NOT NULL CHECK (valor > 0),
    data             date          NOT NULL,
    tipo_despesa     varchar(12)   NOT NULL
                     CHECK (tipo_despesa IN ('hospedagem','transporte','alimentacao')),
    -- atributos específicos de HOSPEDAGEM
    diarias          smallint      CHECK (diarias > 0),
    estabelecimento  varchar(80),
    -- atributos específicos de TRANSPORTE
    meio             varchar(20),
    trecho_origem    varchar(60),
    trecho_destino   varchar(60),
    -- atributo específico de ALIMENTACAO
    refeicao         varchar(20)   CHECK (refeicao IN ('cafe_da_manha','almoco','jantar','lanche')),
    -- INCLUI (1:N total) e PAGA (1:N total): FKs no lado N, NOT NULL
    id_viagem        integer       NOT NULL REFERENCES viagem (id_viagem) ON DELETE CASCADE,
    id_pagador       integer       NOT NULL REFERENCES participante (id_participante),
    -- Só os atributos da subclasse correspondente podem ser preenchidos
    CONSTRAINT ck_despesa_subclasse CHECK (
        (tipo_despesa = 'hospedagem'
            AND diarias IS NOT NULL AND estabelecimento IS NOT NULL
            AND meio IS NULL AND trecho_origem IS NULL AND trecho_destino IS NULL AND refeicao IS NULL)
     OR (tipo_despesa = 'transporte'
            AND meio IS NOT NULL AND trecho_origem IS NOT NULL AND trecho_destino IS NOT NULL
            AND diarias IS NULL AND estabelecimento IS NULL AND refeicao IS NULL)
     OR (tipo_despesa = 'alimentacao'
            AND refeicao IS NOT NULL
            AND diarias IS NULL AND estabelecimento IS NULL
            AND meio IS NULL AND trecho_origem IS NULL AND trecho_destino IS NULL)
    )
);

CREATE TABLE divide_com (
    id_despesa      integer       NOT NULL REFERENCES despesa (id_despesa) ON DELETE CASCADE,
    id_participante integer       NOT NULL REFERENCES participante (id_participante),
    valor_devido    numeric(10,2) NOT NULL CHECK (valor_devido >= 0),
    PRIMARY KEY (id_despesa, id_participante)
);

-- Passo 7: relacionamento ternário ACERTO (devedor, credor, viagem) ------
CREATE TABLE acerto (
    id_devedor integer       NOT NULL REFERENCES participante (id_participante),
    id_credor  integer       NOT NULL REFERENCES participante (id_participante),
    id_viagem  integer       NOT NULL REFERENCES viagem (id_viagem) ON DELETE CASCADE,
    valor      numeric(10,2) NOT NULL CHECK (valor > 0),
    data       date          NOT NULL,
    PRIMARY KEY (id_devedor, id_credor, id_viagem),
    CONSTRAINT ck_acerto_pessoas_distintas CHECK (id_devedor <> id_credor)
);
