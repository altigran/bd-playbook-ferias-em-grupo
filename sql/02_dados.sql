-- Dados de exemplo (esquema ferias). Somas conferíveis à mão.
SET search_path = ferias;

INSERT INTO destino (cidade, pais, moeda) VALUES
 ('Fernando de Noronha', 'Brasil', 'BRL'),   -- id 1
 ('Santarém',            'Brasil', 'BRL');   -- id 2
INSERT INTO destino_perfil_social VALUES
 (1, 'instagram', 'visitnoronha_demo'),
 (2, 'instagram', 'santarem_turismo_demo');

INSERT INTO viagem (titulo, data_inicio, data_fim, id_destino) VALUES
 ('Fernando de Noronha', '2027-01-10', '2027-01-15', 1),   -- id 1
 ('Alter do Chão',       '2027-07-02', '2027-07-05', 2);   -- id 2
INSERT INTO viagem_perfil_social VALUES
 (1, 'instagram', 'ferias_noronha_2027');

INSERT INTO orcamento (valor_limite, data_definicao, id_viagem) VALUES
 (15000.00, '2026-10-05', 1),
 ( 2500.00, '2027-05-20', 2);

INSERT INTO atividade (id_viagem, ordem, titulo, local, data_hora) VALUES
 (1, 1, 'Trilha do Atalaia',        'Praia do Atalaia',   '2027-01-11 08:00'),
 (1, 2, 'Mergulho na Baía dos Porcos', 'Baía dos Porcos', '2027-01-12 09:30'),
 (1, 3, 'Pôr do sol no Forte',      'Forte dos Remédios', '2027-01-13 17:00');

-- Participantes (ids 1..5); Ana convidou Bruno, Carla e Diego; Bruno convidou Eduardo
INSERT INTO participante (nome, sobrenome, email, data_nasc, id_convidante) VALUES
 ('Ana',    'Lima',   'ana.lima@exemplo.com',    '1985-03-12', NULL),  -- 1
 ('Bruno',  'Souza',  'bruno.souza@exemplo.com', '1983-07-30', 1),     -- 2
 ('Carla',  'Mendes', 'carla.mendes@exemplo.com','1990-11-05', 1),     -- 3
 ('Diego',  'Lima',   'diego.lima@exemplo.com',  '2012-08-14', 1),     -- 4 (menor)
 ('Eduardo','Reis',   'eduardo.reis@exemplo.com','1988-01-22', 2);     -- 5

INSERT INTO participante_telefone VALUES
 (1, '+55 92 99111-0001'), (1, '+55 92 3232-0001'),
 (2, '+55 92 99111-0002'),
 (3, '+55 92 99111-0003'),
 (5, '+55 92 99111-0005');
INSERT INTO participante_perfil_social VALUES
 (1, 'instagram', 'ana.lima'),
 (3, 'instagram', 'carla.mendes'), (3, 'x', 'carlamendes');

INSERT INTO motorista VALUES (2, '01234567890', 'B');
INSERT INTO menor VALUES (4, 'termo-autorizacao-2026-0123.pdf', 1);

-- Viagem 1: 5 participantes; Diego tem peso 0,5 (paga meia cota)
INSERT INTO participa (id_participante, id_viagem, peso) VALUES
 (1,1,1.0),(2,1,1.0),(3,1,1.0),(4,1,0.5),(5,1,1.0),
 -- Viagem 2: Ana, Carla e Eduardo (os mesmos aparecem nas duas viagens)
 (1,2,1.0),(3,2,1.0),(5,2,1.0);
INSERT INTO organiza VALUES (1,1),(2,1),(3,2);

-- Despesas da viagem 1 (ids 1..10) -- total 14.295,00
INSERT INTO despesa (descricao, valor, data, tipo_despesa, diarias, estabelecimento, meio, trecho_origem, trecho_destino, refeicao, id_viagem, id_pagador) VALUES
 ('Pousada, 5 diárias',          4500.00, '2027-01-10','hospedagem', 5,'Pousada Vila dos Ventos',NULL,NULL,NULL,NULL,        1,1),
 ('Passagens aéreas',            5400.00, '2026-11-20','transporte', NULL,NULL,'aviao','Recife','Fernando de Noronha',NULL,       1,2),
 ('Aluguel de buggy',            1200.00, '2027-01-11','transporte', NULL,NULL,'buggy','Vila dos Remédios','Praia do Sancho',NULL,1,2),
 ('Jantar no Mergulhão',          450.00, '2027-01-10','alimentacao',NULL,NULL,NULL,NULL,NULL,'jantar',                          1,3),
 ('Almoço na Praia do Leão',      270.00, '2027-01-11','alimentacao',NULL,NULL,NULL,NULL,NULL,'almoco',                          1,5),
 ('Café da manhã na pousada',     135.00, '2027-01-12','alimentacao',NULL,NULL,NULL,NULL,NULL,'cafe_da_manha',                   1,1),
 ('Passeio de barco',             900.00, '2027-01-12','transporte', NULL,NULL,'barco','Porto de Santo Antônio','Baía do Sancho',NULL,1,3),
 ('Jantar de frutos do mar',      360.00, '2027-01-13','alimentacao',NULL,NULL,NULL,NULL,NULL,'jantar',                          1,1),
 ('Noite extra na pousada',       900.00, '2027-01-14','hospedagem', 1,'Pousada Vila dos Ventos',NULL,NULL,NULL,NULL,            1,2),
 ('Almoço de despedida',          180.00, '2027-01-15','alimentacao',NULL,NULL,NULL,NULL,NULL,'almoco',                          1,5);

-- Viagem 2 (ids 11..12) -- total 2.100,00
INSERT INTO despesa (descricao, valor, data, tipo_despesa, diarias, estabelecimento, meio, trecho_origem, trecho_destino, refeicao, id_viagem, id_pagador) VALUES
 ('Pousada, 3 diárias',          1800.00, '2027-07-02','hospedagem', 3,'Pousada Alter Beach',NULL,NULL,NULL,NULL,               2,3),
 ('Jantar em Alter do Chão',      300.00, '2027-07-03','alimentacao',NULL,NULL,NULL,NULL,NULL,'jantar',                          2,1);

-- Divisão: por peso (4,5 unidades) nas despesas 1,2,4,5,6,7,9,10; só adultos (4) nas 3 e 8
INSERT INTO divide_com (id_despesa, id_participante, valor_devido) VALUES
 (1,1,1000.00),(1,2,1000.00),(1,3,1000.00),(1,4, 500.00),(1,5,1000.00),   -- 4500
 (2,1,1200.00),(2,2,1200.00),(2,3,1200.00),(2,4, 600.00),(2,5,1200.00),   -- 5400
 (3,1, 300.00),(3,2, 300.00),(3,3, 300.00),            (3,5, 300.00),     -- 1200
 (4,1, 100.00),(4,2, 100.00),(4,3, 100.00),(4,4,  50.00),(4,5, 100.00),   -- 450
 (5,1,  60.00),(5,2,  60.00),(5,3,  60.00),(5,4,  30.00),(5,5,  60.00),   -- 270
 (6,1,  30.00),(6,2,  30.00),(6,3,  30.00),(6,4,  15.00),(6,5,  30.00),   -- 135
 (7,1, 200.00),(7,2, 200.00),(7,3, 200.00),(7,4, 100.00),(7,5, 200.00),   -- 900
 (8,1,  90.00),(8,2,  90.00),(8,3,  90.00),            (8,5,  90.00),     -- 360
 (9,1, 200.00),(9,2, 200.00),(9,3, 200.00),(9,4, 100.00),(9,5, 200.00),   -- 900
 (10,1, 40.00),(10,2, 40.00),(10,3, 40.00),(10,4, 20.00),(10,5, 40.00),   -- 180
 -- viagem 2: três partes iguais
 (11,1,600.00),(11,3,600.00),(11,5,600.00),
 (12,1,100.00),(12,3,100.00),(12,5,100.00);

-- Acertos (devedor, credor, viagem, valor, data)
INSERT INTO acerto VALUES
 (5, 2, 1, 1500.00, '2027-01-20'),
 (3, 2, 1, 1000.00, '2027-01-20'),
 (4, 1, 1,  400.00, '2027-01-21');
