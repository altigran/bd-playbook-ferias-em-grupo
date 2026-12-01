-- Variante: chave estrangeira composta para fechar duas lacunas semânticas
SET search_path = ferias;

-- R7: só organiza a viagem quem participa dela
CREATE TABLE organiza (
    id_participante integer NOT NULL,
    id_viagem       integer NOT NULL,
    PRIMARY KEY (id_participante, id_viagem),
    FOREIGN KEY (id_participante, id_viagem)
        REFERENCES participa (id_participante, id_viagem)
);

-- R10: o pagador de uma despesa participa da viagem da despesa
-- (no CREATE TABLE de despesa, em vez de duas chaves estrangeiras simples)
--   id_viagem  integer NOT NULL,
--   id_pagador integer NOT NULL,
--   FOREIGN KEY (id_pagador, id_viagem)
--       REFERENCES participa (id_participante, id_viagem)
