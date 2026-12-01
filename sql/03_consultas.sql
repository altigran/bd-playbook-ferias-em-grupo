-- Consultas de verificação e de uso (esquema ferias)
SET search_path = ferias;

-- Visão auxiliar: saldo = pagou - deve + acertos feitos (como devedor) - acertos recebidos (como credor)
CREATE OR REPLACE VIEW v_saldo_viagem AS
SELECT p.id_viagem, pa.id_participante, pa.nome,
       COALESCE((SELECT sum(d.valor) FROM despesa d
                  WHERE d.id_viagem = p.id_viagem AND d.id_pagador = p.id_participante), 0) AS pagou,
       COALESCE((SELECT sum(dc.valor_devido) FROM divide_com dc JOIN despesa d USING (id_despesa)
                  WHERE d.id_viagem = p.id_viagem AND dc.id_participante = p.id_participante), 0) AS deve,
       COALESCE((SELECT sum(a.valor) FROM acerto a
                  WHERE a.id_viagem = p.id_viagem AND a.id_devedor = p.id_participante), 0) AS acertos_feitos,
       COALESCE((SELECT sum(a.valor) FROM acerto a
                  WHERE a.id_viagem = p.id_viagem AND a.id_credor = p.id_participante), 0) AS acertos_recebidos
FROM participa p JOIN participante pa USING (id_participante);

-- (1) Participantes com idade derivada e telefones
SELECT p.id_participante, p.nome, p.sobrenome, p.idade,
       COALESCE(string_agg(t.telefone, ', ' ORDER BY t.telefone), '(sem telefone)') AS telefones
FROM v_participante p LEFT JOIN participante_telefone t USING (id_participante)
GROUP BY p.id_participante, p.nome, p.sobrenome, p.idade
ORDER BY p.id_participante;

-- (2) Total gasto por viagem
SELECT v.id_viagem, v.titulo, sum(d.valor) AS total_gasto
FROM viagem v JOIN despesa d USING (id_viagem)
GROUP BY v.id_viagem, v.titulo ORDER BY v.id_viagem;

-- (3) Saldo de cada participante em cada viagem (soma por viagem deve dar zero)
SELECT id_viagem, nome, pagou, deve, acertos_feitos, acertos_recebidos,
       pagou - deve + acertos_feitos - acertos_recebidos AS saldo
FROM v_saldo_viagem ORDER BY id_viagem, id_participante;

-- (3b) Conferência: soma dos saldos por viagem
SELECT id_viagem, sum(pagou - deve + acertos_feitos - acertos_recebidos) AS soma_saldos
FROM v_saldo_viagem GROUP BY id_viagem ORDER BY id_viagem;

-- (4) Quem deve e quem tem a receber (forma simplificada), viagem 1
SELECT nome,
       CASE WHEN s > 0 THEN 'tem a receber' ELSE 'deve pagar' END AS situacao,
       abs(s) AS valor
FROM (SELECT nome, pagou - deve + acertos_feitos - acertos_recebidos AS s
      FROM v_saldo_viagem WHERE id_viagem = 1) x
WHERE s <> 0 ORDER BY s DESC;

-- (5) Despesas de hospedagem com seus atributos específicos
SELECT id_despesa, id_viagem, descricao, valor, diarias, estabelecimento
FROM despesa WHERE tipo_despesa = 'hospedagem' ORDER BY id_despesa;

-- (6) Verificação: organizadores que não constam em PARTICIPA da mesma viagem (esperado: 0 linhas)
SELECT o.id_participante, o.id_viagem
FROM organiza o
WHERE NOT EXISTS (SELECT 1 FROM participa p
                  WHERE p.id_participante = o.id_participante AND p.id_viagem = o.id_viagem);

-- (7) Verificação: despesas cujo pagador não participa da viagem da despesa (esperado: 0 linhas)
SELECT d.id_despesa, d.id_viagem, d.id_pagador
FROM despesa d
WHERE NOT EXISTS (SELECT 1 FROM participa p
                  WHERE p.id_participante = d.id_pagador AND p.id_viagem = d.id_viagem);

-- (8) Perfis sociais da viagem 1 e do seu destino
SELECT 'viagem' AS origem, rede, usuario FROM viagem_perfil_social WHERE id_viagem = 1
UNION ALL
SELECT 'destino', dps.rede, dps.usuario
FROM viagem v JOIN destino_perfil_social dps USING (id_destino) WHERE v.id_viagem = 1;

-- (9) Verificação: despesas cuja divisão não soma o valor da despesa (esperado: 0 linhas)
SELECT d.id_despesa, d.valor, COALESCE(sum(dc.valor_devido), 0) AS soma_divisao
FROM despesa d LEFT JOIN divide_com dc USING (id_despesa)
GROUP BY d.id_despesa, d.valor
HAVING d.valor <> COALESCE(sum(dc.valor_devido), 0);

-- (10) Verificação: participantes que são MOTORISTA e MENOR ao mesmo tempo (esperado: 0 linhas)
SELECT id_participante FROM motorista INTERSECT SELECT id_participante FROM menor;

-- (11) Demonstração: as verificações (6), (7) e a disjunção detectam/barram dados incoerentes
BEGIN;
INSERT INTO organiza VALUES (2, 2);                       -- Bruno organiza a viagem 2 sem participar
INSERT INTO despesa (descricao, valor, data, tipo_despesa, refeicao, id_viagem, id_pagador)
VALUES ('Lanche pago por quem não participa', 50.00, '2027-07-03', 'alimentacao', 'lanche', 2, 2);
SELECT 'organizador fora de PARTICIPA' AS problema, o.id_participante, o.id_viagem
FROM organiza o WHERE NOT EXISTS (SELECT 1 FROM participa p
     WHERE p.id_participante = o.id_participante AND p.id_viagem = o.id_viagem)
UNION ALL
SELECT 'pagador fora de PARTICIPA', d.id_pagador, d.id_viagem
FROM despesa d WHERE NOT EXISTS (SELECT 1 FROM participa p
     WHERE p.id_participante = d.id_pagador AND p.id_viagem = d.id_viagem);
ROLLBACK;

-- (12) Demonstração: o gatilho barra um MENOR que também seria MOTORISTA, e o CHECK barra atributo de outra subclasse
DO $$
BEGIN
    BEGIN
        INSERT INTO motorista VALUES (4, '99999999999', 'B');
    EXCEPTION WHEN OTHERS THEN
        RAISE NOTICE 'gatilho barrou: %', SQLERRM;
    END;
    BEGIN
        INSERT INTO despesa (descricao, valor, data, tipo_despesa, diarias, refeicao, id_viagem, id_pagador)
        VALUES ('hospedagem com refeição', 10, '2027-01-10', 'hospedagem', 1, 'jantar', 1, 1);
    EXCEPTION WHEN OTHERS THEN
        RAISE NOTICE 'CHECK barrou: %', SQLERRM;
    END;
END $$;
