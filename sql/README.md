# Esquema físico: férias em grupo (PostgreSQL 16)

Executado de verdade em PostgreSQL 16 (imagem `postgres:16` via Colima/Docker), em 01/12/2026.
Ordem: `01_ddl.sql` → `02_dados.sql` → `03_consultas.sql`. Tudo vive no schema `ferias`.
A idade (`v_participante`) usa `current_date`; os valores abaixo valem para a data de execução.

## Decisões e ajustes em relação ao esquema combinado

- **Fórmula do saldo corrigida.** O enunciado pedia `pagou − deve + acertos recebidos − acertos pagos`. Com esse sinal, quem recebe um acerto ficaria com saldo maior, quando deveria diminuir (o crédito foi quitado). Usado: `pagou − deve + acertos feitos (como devedor) − acertos recebidos (como credor)`. A soma por viagem dá zero.
- **Disjunção MOTORISTA × MENOR:** garantida por gatilho (`BEFORE INSERT OR UPDATE` nas duas tabelas). Um CHECK não enxerga outra tabela. A consulta (10) é a verificação equivalente, caso o gatilho seja desligado.
- **Alimentação:** usa só `refeicao`; o nome do restaurante fica em `descricao` (`estabelecimento` é exclusivo de hospedagem, como combinado).
- As lacunas semânticas (consultas 6 e 7) **não** têm restrição declarativa; os dados de exemplo são coerentes, e o item (11) mostra as consultas detectando dados incoerentes dentro de uma transação revertida.
- `divide_com` não garante sozinho que a soma dos `valor_devido` iguale `despesa.valor` nem que o devedor participe da viagem; a consulta (9) verifica a soma.

## Conferência à mão (viagem 1, Fernando de Noronha)

- Total: 4500 + 5400 + 1200 + 450 + 270 + 135 + 900 + 360 + 900 + 180 = **14.295,00**.
- Pagou: Ana 4.995 (4500+135+360), Bruno 7.500 (5400+1200+900), Carla 1.350 (450+900), Eduardo 450 (270+180), Diego 0 → soma 14.295.
- Deve: quatro adultos 3.220 cada, Diego 1.415 → soma 14.295.
- Saldo sem acertos: +1775, +4280, −1870, −1415, −2770 (soma 0). Acertos: Eduardo→Bruno 1.500, Carla→Bruno 1.000, Diego→Ana 400. Saldo final igual ao da consulta 3.

## Saídas reais

```
SET
CREATE VIEW
 id_participante |  nome   | sobrenome | idade |              telefones              
-----------------+---------+-----------+-------+-------------------------------------
               1 | Ana     | Lima      |    41 | +55 92 3232-0001, +55 92 99111-0001
               2 | Bruno   | Souza     |    43 | +55 92 99111-0002
               3 | Carla   | Mendes    |    36 | +55 92 99111-0003
               4 | Diego   | Lima      |    14 | (sem telefone)
               5 | Eduardo | Reis      |    38 | +55 92 99111-0005
(5 rows)

 id_viagem |       titulo        | total_gasto 
-----------+---------------------+-------------
         1 | Fernando de Noronha |    14295.00
         2 | Alter do Chão       |     2100.00
(2 rows)

 id_viagem |  nome   |  pagou  |  deve   | acertos_feitos | acertos_recebidos |  saldo   
-----------+---------+---------+---------+----------------+-------------------+----------
         1 | Ana     | 4995.00 | 3220.00 |              0 |            400.00 |  1375.00
         1 | Bruno   | 7500.00 | 3220.00 |              0 |           2500.00 |  1780.00
         1 | Carla   | 1350.00 | 3220.00 |        1000.00 |                 0 |  -870.00
         1 | Diego   |       0 | 1415.00 |         400.00 |                 0 | -1015.00
         1 | Eduardo |  450.00 | 3220.00 |        1500.00 |                 0 | -1270.00
         2 | Ana     |  300.00 |  700.00 |              0 |                 0 |  -400.00
         2 | Carla   | 1800.00 |  700.00 |              0 |                 0 |  1100.00
         2 | Eduardo |       0 |  700.00 |              0 |                 0 |  -700.00
(8 rows)

 id_viagem | soma_saldos 
-----------+-------------
         1 |        0.00
         2 |        0.00
(2 rows)

  nome   |   situacao    |  valor  
---------+---------------+---------
 Bruno   | tem a receber | 1780.00
 Ana     | tem a receber | 1375.00
 Carla   | deve pagar    |  870.00
 Diego   | deve pagar    | 1015.00
 Eduardo | deve pagar    | 1270.00
(5 rows)

 id_despesa | id_viagem |       descricao        |  valor  | diarias |     estabelecimento     
------------+-----------+------------------------+---------+---------+-------------------------
          1 |         1 | Pousada, 5 diárias     | 4500.00 |       5 | Pousada Vila dos Ventos
          9 |         1 | Noite extra na pousada |  900.00 |       1 | Pousada Vila dos Ventos
         11 |         2 | Pousada, 3 diárias     | 1800.00 |       3 | Pousada Alter Beach
(3 rows)

 id_participante | id_viagem 
-----------------+-----------
(0 rows)

 id_despesa | id_viagem | id_pagador 
------------+-----------+------------
(0 rows)

 origem  |   rede    |       usuario       
---------+-----------+---------------------
 viagem  | instagram | ferias_noronha_2027
 destino | instagram | visitnoronha_demo
(2 rows)

 id_despesa | valor | soma_divisao 
------------+-------+--------------
(0 rows)

 id_participante 
-----------------
(0 rows)

BEGIN
INSERT 0 1
INSERT 0 1
           problema            | id_participante | id_viagem 
-------------------------------+-----------------+-----------
 organizador fora de PARTICIPA |               2 |         2
 pagador fora de PARTICIPA     |               2 |         2
(2 rows)

ROLLBACK
NOTICE:  gatilho barrou: participante 4 já é MENOR e não pode ser MOTORISTA
NOTICE:  CHECK barrou: new row for relation "despesa" violates check constraint "ck_despesa_subclasse"
DO
```

Leitura: (1) idades e telefones, Diego sem telefone; (2) totais 14.295,00 e 2.100,00; (3)/(3b) saldos e soma zero nas duas viagens; (4) quem recebe e quem paga; (5) três hospedagens com `diarias`/`estabelecimento`; (6), (7), (9), (10) retornam 0 linhas (dados coerentes); (8) perfis da viagem e do destino; (11) as verificações pegam os dois problemas inseridos (revertidos com `ROLLBACK`); (12) gatilho e CHECK barram os casos inválidos.
