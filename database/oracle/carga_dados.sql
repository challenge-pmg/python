-----------------------------------------------------------------
-- Script de carga de dados para testes locais / front-end
-- Execute depois de criar as tabelas (create_pgr_sprint4.sql).
-----------------------------------------------------------------

-----------------------------------------------------------------
-- Tipos de profissional (base)
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE (nome_tipo)
SELECT 'Clinico Geral' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE WHERE nome_tipo = 'Clinico Geral'
);

INSERT INTO T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE (nome_tipo)
SELECT 'Enfermagem' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE WHERE nome_tipo = 'Enfermagem'
);

INSERT INTO T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE (nome_tipo)
SELECT 'Administrativo' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE WHERE nome_tipo = 'Administrativo'
);

-----------------------------------------------------------------
-- Usuários e pacientes (base)
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role)
SELECT 'Ana Paciente', 'ana.paciente@hc.com', '123456', 'PACIENTE' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_USUARIO WHERE email = 'ana.paciente@hc.com'
);

INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role)
SELECT 'Bruno Paciente', 'bruno.paciente@hc.com', '123456', 'PACIENTE' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_USUARIO WHERE email = 'bruno.paciente@hc.com'
);

INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role)
SELECT 'Carla Paciente', 'carla.paciente@hc.com', '123456', 'PACIENTE' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_USUARIO WHERE email = 'carla.paciente@hc.com'
);

INSERT INTO T_TDSPW_PGR_PACIENTE (id_usuario, cpf, sexo, dt_nascimento, telefone, cidade, status)
SELECT u.id_usuario, '12345678901', 'F', DATE '1994-03-12', '11988887777', 'Sao Paulo', 'ATIVO'
FROM T_TDSPW_PGR_USUARIO u
WHERE u.email = 'ana.paciente@hc.com'
  AND NOT EXISTS (SELECT 1 FROM T_TDSPW_PGR_PACIENTE WHERE cpf = '12345678901');

INSERT INTO T_TDSPW_PGR_PACIENTE (id_usuario, cpf, sexo, dt_nascimento, telefone, cidade, status)
SELECT u.id_usuario, '98765432100', 'M', DATE '1990-07-02', '11977776666', 'Campinas', 'ATIVO'
FROM T_TDSPW_PGR_USUARIO u
WHERE u.email = 'bruno.paciente@hc.com'
  AND NOT EXISTS (SELECT 1 FROM T_TDSPW_PGR_PACIENTE WHERE cpf = '98765432100');

INSERT INTO T_TDSPW_PGR_PACIENTE (id_usuario, cpf, sexo, dt_nascimento, telefone, cidade, status)
SELECT u.id_usuario, '32165498701', 'F', DATE '1992-08-21', '11966665555', 'Santos', 'ATIVO'
FROM T_TDSPW_PGR_USUARIO u
WHERE u.email = 'carla.paciente@hc.com'
  AND NOT EXISTS (SELECT 1 FROM T_TDSPW_PGR_PACIENTE WHERE cpf = '32165498701');

-----------------------------------------------------------------
-- Usuários e profissionais (base)
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role)
SELECT 'Dr. Henrique Souza', 'henrique.prof@hc.com', '123456', 'PROFISSIONAL' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_USUARIO WHERE email = 'henrique.prof@hc.com'
);

INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role)
SELECT 'Dra. Marina Costa', 'marina.prof@hc.com', '123456', 'PROFISSIONAL' FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_USUARIO WHERE email = 'marina.prof@hc.com'
);

INSERT INTO T_TDSPW_PGR_PROFISSIONAL_SAUDE (id_usuario, id_tipo_profissional, crm, status)
SELECT u.id_usuario,
       (SELECT id_tipo_profissional FROM T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE WHERE nome_tipo = 'Clinico Geral'),
       'CRM123456',
       'ATIVO'
FROM T_TDSPW_PGR_USUARIO u
WHERE u.email = 'henrique.prof@hc.com'
  AND NOT EXISTS (SELECT 1 FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE WHERE crm = 'CRM123456');

INSERT INTO T_TDSPW_PGR_PROFISSIONAL_SAUDE (id_usuario, id_tipo_profissional, crm, status)
SELECT u.id_usuario,
       (SELECT id_tipo_profissional FROM T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE WHERE nome_tipo = 'Enfermagem'),
       'COREN98765',
       'ATIVO'
FROM T_TDSPW_PGR_USUARIO u
WHERE u.email = 'marina.prof@hc.com'
  AND NOT EXISTS (SELECT 1 FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE WHERE crm = 'COREN98765');

-----------------------------------------------------------------
-- Disponibilidades iniciais
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_DISPONIBILIDADE (id_profissional, data_hora, status)
SELECT pr.id_profissional,
       TO_TIMESTAMP('2030-01-10 09:00', 'YYYY-MM-DD HH24:MI'),
       'LIVRE'
FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE pr
JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
WHERE u.email = 'henrique.prof@hc.com'
  AND NOT EXISTS (
        SELECT 1 FROM T_TDSPW_PGR_DISPONIBILIDADE d
        WHERE d.id_profissional = pr.id_profissional
          AND d.data_hora = TO_TIMESTAMP('2030-01-10 09:00', 'YYYY-MM-DD HH24:MI')
  );

INSERT INTO T_TDSPW_PGR_DISPONIBILIDADE (id_profissional, data_hora, status)
SELECT pr.id_profissional,
       TO_TIMESTAMP('2030-01-10 10:00', 'YYYY-MM-DD HH24:MI'),
       'RESERVADA'
FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE pr
JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
WHERE u.email = 'henrique.prof@hc.com'
  AND NOT EXISTS (
        SELECT 1 FROM T_TDSPW_PGR_DISPONIBILIDADE d
        WHERE d.id_profissional = pr.id_profissional
          AND d.data_hora = TO_TIMESTAMP('2030-01-10 10:00', 'YYYY-MM-DD HH24:MI')
  );

INSERT INTO T_TDSPW_PGR_DISPONIBILIDADE (id_profissional, data_hora, status)
SELECT pr.id_profissional,
       TO_TIMESTAMP('2030-01-11 14:00', 'YYYY-MM-DD HH24:MI'),
       'RESERVADA'
FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE pr
JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
WHERE u.email = 'marina.prof@hc.com'
  AND NOT EXISTS (
        SELECT 1 FROM T_TDSPW_PGR_DISPONIBILIDADE d
        WHERE d.id_profissional = pr.id_profissional
          AND d.data_hora = TO_TIMESTAMP('2030-01-11 14:00', 'YYYY-MM-DD HH24:MI')
  );

INSERT INTO T_TDSPW_PGR_DISPONIBILIDADE (id_profissional, data_hora, status)
SELECT pr.id_profissional,
       TO_TIMESTAMP('2030-01-11 15:00', 'YYYY-MM-DD HH24:MI'),
       'LIVRE'
FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE pr
JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
WHERE u.email = 'marina.prof@hc.com'
  AND NOT EXISTS (
        SELECT 1 FROM T_TDSPW_PGR_DISPONIBILIDADE d
        WHERE d.id_profissional = pr.id_profissional
          AND d.data_hora = TO_TIMESTAMP('2030-01-11 15:00', 'YYYY-MM-DD HH24:MI')
  );

-----------------------------------------------------------------
-- Consultas básicas
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_CONSULTA (
    id_paciente,
    id_profissional,
    id_disponibilidade,
    id_usuario_agendador,
    data_hora,
    tipo_consulta,
    link_acesso,
    status
)
SELECT
    (SELECT p.id_paciente FROM T_TDSPW_PGR_PACIENTE p JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = p.id_usuario
     WHERE u.email = 'ana.paciente@hc.com'),
    (SELECT pr.id_profissional FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE pr JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
     WHERE u.email = 'henrique.prof@hc.com'),
    (SELECT d.id_disponibilidade FROM T_TDSPW_PGR_DISPONIBILIDADE d
     JOIN T_TDSPW_PGR_PROFISSIONAL_SAUDE pr ON pr.id_profissional = d.id_profissional
     JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
     WHERE u.email = 'henrique.prof@hc.com'
       AND d.data_hora = TO_TIMESTAMP('2030-01-10 10:00', 'YYYY-MM-DD HH24:MI')),
    NULL,
    TO_TIMESTAMP('2030-01-10 10:00', 'YYYY-MM-DD HH24:MI'),
    'TELECONSULTA',
    'https://meet.hc.com/ana-henrique',
    'AGENDADA'
FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_CONSULTA
    WHERE id_paciente = (SELECT p.id_paciente FROM T_TDSPW_PGR_PACIENTE p JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = p.id_usuario
                         WHERE u.email = 'ana.paciente@hc.com')
      AND data_hora = TO_TIMESTAMP('2030-01-10 10:00', 'YYYY-MM-DD HH24:MI')
);

INSERT INTO T_TDSPW_PGR_CONSULTA (
    id_paciente,
    id_profissional,
    id_disponibilidade,
    id_usuario_agendador,
    data_hora,
    tipo_consulta,
    link_acesso,
    status
)
SELECT
    (SELECT p.id_paciente FROM T_TDSPW_PGR_PACIENTE p JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = p.id_usuario
     WHERE u.email = 'bruno.paciente@hc.com'),
    (SELECT pr.id_profissional FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE pr JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
     WHERE u.email = 'marina.prof@hc.com'),
    (SELECT d.id_disponibilidade FROM T_TDSPW_PGR_DISPONIBILIDADE d
     JOIN T_TDSPW_PGR_PROFISSIONAL_SAUDE pr ON pr.id_profissional = d.id_profissional
     JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = pr.id_usuario
     WHERE u.email = 'marina.prof@hc.com'
       AND d.data_hora = TO_TIMESTAMP('2030-01-11 14:00', 'YYYY-MM-DD HH24:MI')),
    NULL,
    TO_TIMESTAMP('2030-01-11 14:00', 'YYYY-MM-DD HH24:MI'),
    'PRESENCIAL',
    NULL,
    'AGENDADA'
FROM dual
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_CONSULTA
    WHERE id_paciente = (SELECT p.id_paciente FROM T_TDSPW_PGR_PACIENTE p JOIN T_TDSPW_PGR_USUARIO u ON u.id_usuario = p.id_usuario
                         WHERE u.email = 'bruno.paciente@hc.com')
      AND data_hora = TO_TIMESTAMP('2030-01-11 14:00', 'YYYY-MM-DD HH24:MI')
);

-----------------------------------------------------------------
-- Usuários adicionais (sem uso de sequences)
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role, criado_em)
WITH novos_usuarios AS (
    SELECT 'Alice Souza' AS nome, 'alice.souza01@exemplo.com' AS email, 'PACIENTE' AS perfil FROM dual UNION ALL
    SELECT 'Bianca Lima', 'bianca.lima02@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Carlos Mendes', 'carlos.mendes03@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Diego Torres', 'diego.torres04@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Elisa Prado', 'elisa.prado05@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Felipe Araujo', 'felipe.araujo06@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Gabriela Neri', 'gabriela.neri07@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Heitor Braga', 'heitor.braga08@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Joana Faria', 'joana.faria09@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Larissa Couto', 'larissa.couto10@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Laura Rios', 'laura.rios11@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Rafael Gomes', 'rafael.gomes12@exemplo.com', 'PACIENTE' FROM dual UNION ALL
    SELECT 'Marcos Vidal', 'marcos.vidal13@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Natalia Rezende', 'natalia.rezende14@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Otavio Campos', 'otavio.campos15@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Paula Ferraz', 'paula.ferraz16@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Renato Leme', 'renato.leme17@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Sofia Teles', 'sofia.teles18@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Thiago Cruz', 'thiago.cruz19@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Ursula Meireles', 'ursula.meireles20@exemplo.com', 'PROFISSIONAL' FROM dual UNION ALL
    SELECT 'Victor Azevedo', 'victor.azevedo21@exemplo.com', 'PROFISSIONAL' FROM dual
)
SELECT n.nome, n.email, 'hash', n.perfil, SYSTIMESTAMP
FROM novos_usuarios n
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_USUARIO u WHERE u.email = n.email
);
-----------------------------------------------------------------
-- Tipos adicionais
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE (nome_tipo)
WITH novos_tipos AS (
    SELECT 'Medico' AS nome_tipo FROM dual UNION ALL
    SELECT 'Enfermeiro' FROM dual UNION ALL
    SELECT 'Fisioterapeuta' FROM dual UNION ALL
    SELECT 'Psicologo' FROM dual UNION ALL
    SELECT 'Dentista' FROM dual UNION ALL
    SELECT 'Nutricionista' FROM dual UNION ALL
    SELECT 'Cardiologista' FROM dual UNION ALL
    SELECT 'Ortopedista' FROM dual UNION ALL
    SELECT 'Terapeuta Ocupacional' FROM dual UNION ALL
    SELECT 'Fonoaudiologo' FROM dual UNION ALL
    SELECT 'Dermatologista' FROM dual
)
SELECT t.nome_tipo
FROM novos_tipos t
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE tp WHERE tp.nome_tipo = t.nome_tipo
);
-----------------------------------------------------------------
-- Pacientes adicionais
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_PACIENTE (id_usuario, cpf, sexo, dt_nascimento, telefone, cidade, status)
WITH novos_pacientes AS (
    SELECT 'alice.souza01@exemplo.com' AS email_usuario, '11122233344' AS cpf, 'F' AS sexo,
           DATE '1991-05-10' AS dt_nascimento, '11911112222' AS telefone, 'Sao Paulo' AS cidade, 'ATIVO' AS status_col FROM dual UNION ALL
    SELECT 'bianca.lima02@exemplo.com', '22233344455', 'F', DATE '1990-08-14', '11922223333', 'Campinas', 'ATIVO' FROM dual UNION ALL
    SELECT 'carlos.mendes03@exemplo.com', '33344455566', 'M', DATE '1988-02-19', '11933334444', 'Santos', 'ATIVO' FROM dual UNION ALL
    SELECT 'diego.torres04@exemplo.com', '44455566677', 'M', DATE '1985-11-02', '11944445555', 'Sorocaba', 'INATIVO' FROM dual UNION ALL
    SELECT 'elisa.prado05@exemplo.com', '55566677788', 'F', DATE '1993-01-27', '11955556666', 'Guarulhos', 'ATIVO' FROM dual UNION ALL
    SELECT 'felipe.araujo06@exemplo.com', '66677788899', 'M', DATE '1992-04-17', '11966667777', 'Osasco', 'ATIVO' FROM dual UNION ALL
    SELECT 'gabriela.neri07@exemplo.com', '77788899900', 'F', DATE '1995-09-09', '11977778888', 'Jundiai', 'ATIVO' FROM dual UNION ALL
    SELECT 'heitor.braga08@exemplo.com', '88899900011', 'M', DATE '1989-12-30', '11988889999', 'Ribeirao Preto', 'ATIVO' FROM dual UNION ALL
    SELECT 'joana.faria09@exemplo.com', '99900011122', 'F', DATE '1994-06-03', '11900001111', 'Bauru', 'INATIVO' FROM dual UNION ALL
    SELECT 'larissa.couto10@exemplo.com', '10111213140', 'F', DATE '1996-03-23', '11910111213', 'Sao Jose dos Campos', 'ATIVO' FROM dual UNION ALL
    SELECT 'laura.rios11@exemplo.com', '11199988877', 'F', DATE '1993-12-11', '11990909090', 'Sao Paulo', 'ATIVO' FROM dual UNION ALL
    SELECT 'rafael.gomes12@exemplo.com', '22200099988', 'M', DATE '1987-07-07', '11980808080', 'Campinas', 'ATIVO' FROM dual
)
SELECT u.id_usuario,
       p.cpf,
       p.sexo,
       p.dt_nascimento,
       p.telefone,
       p.cidade,
       p.status_col
FROM novos_pacientes p
JOIN T_TDSPW_PGR_USUARIO u ON u.email = p.email_usuario
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_PACIENTE pa WHERE pa.cpf = p.cpf
);
-----------------------------------------------------------------
-- Profissionais adicionais
-----------------------------------------------------------------
INSERT INTO T_TDSPW_PGR_PROFISSIONAL_SAUDE (id_usuario, id_tipo_profissional, crm, status)
WITH novos_profissionais AS (
    SELECT 'marcos.vidal13@exemplo.com' AS email_usuario, 'Medico' AS nome_tipo, 'CRM9001' AS crm, 'ATIVO' AS status_col FROM dual UNION ALL
    SELECT 'natalia.rezende14@exemplo.com', 'Enfermeiro', 'COREN8001', 'ATIVO' FROM dual UNION ALL
    SELECT 'otavio.campos15@exemplo.com', 'Fisioterapeuta', 'CREFITO7001', 'ATIVO' FROM dual UNION ALL
    SELECT 'paula.ferraz16@exemplo.com', 'Psicologo', NULL, 'ATIVO' FROM dual UNION ALL
    SELECT 'renato.leme17@exemplo.com', 'Dentista', 'CRO6001', 'INATIVO' FROM dual UNION ALL
    SELECT 'sofia.teles18@exemplo.com', 'Nutricionista', NULL, 'ATIVO' FROM dual UNION ALL
    SELECT 'thiago.cruz19@exemplo.com', 'Cardiologista', 'CRM5001', 'ATIVO' FROM dual UNION ALL
    SELECT 'ursula.meireles20@exemplo.com', 'Ortopedista', 'CRM4001', 'ATIVO' FROM dual UNION ALL
    SELECT 'victor.azevedo21@exemplo.com', 'Terapeuta Ocupacional', NULL, 'ATIVO' FROM dual
)
SELECT u.id_usuario,
       tp.id_tipo_profissional,
       np.crm,
       np.status_col
FROM novos_profissionais np
JOIN T_TDSPW_PGR_USUARIO u ON u.email = np.email_usuario
JOIN T_TDSPW_PGR_TIPO_PROFISSIONAL_SAUDE tp ON tp.nome_tipo = np.nome_tipo
WHERE NOT EXISTS (
    SELECT 1 FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE pr WHERE pr.id_usuario = u.id_usuario
);
-----------------------------------------------------------------
-- Disponibilidades para próximos 30 dias (profissionais ativos)
-----------------------------------------------------------------
DECLARE
    v_base_date DATE := TRUNC(SYSDATE) + 1;
    v_slot TIMESTAMP;
BEGIN
    FOR prof_rec IN (
        SELECT id_profissional
        FROM T_TDSPW_PGR_PROFISSIONAL_SAUDE
        WHERE status = 'ATIVO'
    ) LOOP
        FOR day_offset IN 0 .. 29 LOOP
            FOR hour_offset IN 9 .. 17 LOOP
                v_slot := CAST(v_base_date + day_offset AS TIMESTAMP) + NUMTODSINTERVAL(hour_offset, 'HOUR');
                INSERT INTO T_TDSPW_PGR_DISPONIBILIDADE (id_profissional, data_hora, status, criado_em)
                SELECT prof_rec.id_profissional, v_slot, 'LIVRE', SYSTIMESTAMP
                FROM dual
                WHERE NOT EXISTS (
                    SELECT 1 FROM T_TDSPW_PGR_DISPONIBILIDADE d
                    WHERE d.id_profissional = prof_rec.id_profissional
                      AND d.data_hora = v_slot
                );
            END LOOP;
        END LOOP;
    END LOOP;
END;
/

-----------------------------------------------------------------
-- Consultas, mensagens, acessos e feedbacks adicionais
-----------------------------------------------------------------
DECLARE
    TYPE num_table IS TABLE OF NUMBER;
    v_pacientes   num_table;
    v_atendentes  num_table;
    v_needed      CONSTANT PLS_INTEGER := 24;
    v_inserted    PLS_INTEGER := 0;
    v_patient_id  NUMBER;
    v_atendente_id NUMBER;
    v_tipo_consulta VARCHAR2(20);
    v_status_consulta VARCHAR2(20);
    v_consulta_id  NUMBER;
    v_link_final   VARCHAR2(255);
    v_feedback_nota NUMBER;
    v_extra_msg_tipo VARCHAR2(20);
BEGIN
    SELECT id_paciente BULK COLLECT INTO v_pacientes
    FROM T_TDSPW_PGR_PACIENTE
    ORDER BY id_paciente;

    SELECT id_usuario BULK COLLECT INTO v_atendentes
    FROM T_TDSPW_PGR_USUARIO
    WHERE role = 'PROFISSIONAL'
    ORDER BY id_usuario;

    IF v_pacientes.COUNT = 0 OR v_atendentes.COUNT = 0 THEN
        RETURN;
    END IF;

    FOR disp_rec IN (
        SELECT d.id_disponibilidade,
               d.id_profissional,
               d.data_hora
        FROM T_TDSPW_PGR_DISPONIBILIDADE d
        JOIN T_TDSPW_PGR_PROFISSIONAL_SAUDE pr ON pr.id_profissional = d.id_profissional
        WHERE pr.status = 'ATIVO'
          AND d.status = 'LIVRE'
        ORDER BY d.data_hora, d.id_disponibilidade
    ) LOOP
        EXIT WHEN v_inserted >= v_needed;

        v_patient_id := v_pacientes(MOD(v_inserted, v_pacientes.COUNT) + 1);
        v_atendente_id := v_atendentes(MOD(v_inserted, v_atendentes.COUNT) + 1);
        v_tipo_consulta := CASE WHEN MOD(v_inserted, 2) = 0 THEN 'TELECONSULTA' ELSE 'PRESENCIAL' END;

        IF v_inserted < 16 THEN
            v_status_consulta := 'REALIZADA';
        ELSIF MOD(v_inserted, 3) = 0 THEN
            v_status_consulta := 'AGENDADA';
        ELSIF MOD(v_inserted, 3) = 1 THEN
            v_status_consulta := 'CANCELADA';
        ELSE
            v_status_consulta := 'FALTOU';
        END IF;

        BEGIN
            SELECT id_consulta
            INTO v_consulta_id
            FROM T_TDSPW_PGR_CONSULTA
            WHERE id_paciente = v_patient_id
              AND id_profissional = disp_rec.id_profissional
              AND data_hora = disp_rec.data_hora;
            CONTINUE;
        EXCEPTION
            WHEN NO_DATA_FOUND THEN
                INSERT INTO T_TDSPW_PGR_CONSULTA (
                    id_paciente,
                    id_profissional,
                    id_disponibilidade,
                    id_usuario_agendador,
                    data_hora,
                    tipo_consulta,
                    link_acesso,
                    status,
                    criado_em
                )
                VALUES (
                    v_patient_id,
                    disp_rec.id_profissional,
                    disp_rec.id_disponibilidade,
                    v_atendente_id,
                    disp_rec.data_hora,
                    v_tipo_consulta,
                    NULL,
                    v_status_consulta,
                    SYSTIMESTAMP
                )
                RETURNING id_consulta INTO v_consulta_id;
        END;

        v_link_final := CASE
            WHEN v_tipo_consulta = 'TELECONSULTA' THEN 'https://meet.exemplo.com/c/' || TO_CHAR(v_consulta_id)
            ELSE NULL
        END;

        UPDATE T_TDSPW_PGR_CONSULTA
        SET link_acesso = v_link_final,
            id_usuario_agendador = v_atendente_id,
            tipo_consulta = v_tipo_consulta,
            status = v_status_consulta
        WHERE id_consulta = v_consulta_id;

        UPDATE T_TDSPW_PGR_DISPONIBILIDADE
        SET status = 'RESERVADA'
        WHERE id_disponibilidade = disp_rec.id_disponibilidade
          AND status <> 'RESERVADA';

        INSERT INTO T_TDSPW_PGR_MENSAGEM_AUTOMATICA (
            id_consulta,
            horario_envio,
            tipo_mensagem,
            conteudo
        )
        SELECT v_consulta_id,
               disp_rec.data_hora - NUMTODSINTERVAL(24, 'HOUR'),
               'LEMBRETE_24H',
               'Lembrete enviado 24h antes.'
        FROM dual
        WHERE NOT EXISTS (
            SELECT 1 FROM T_TDSPW_PGR_MENSAGEM_AUTOMATICA m
            WHERE m.id_consulta = v_consulta_id
              AND m.tipo_mensagem = 'LEMBRETE_24H'
        );

        v_extra_msg_tipo := CASE WHEN v_tipo_consulta = 'TELECONSULTA' THEN 'LEMBRETE_3H' ELSE 'CONFIRMACAO' END;

        INSERT INTO T_TDSPW_PGR_MENSAGEM_AUTOMATICA (
            id_consulta,
            horario_envio,
            tipo_mensagem,
            conteudo
        )
        SELECT v_consulta_id,
               disp_rec.data_hora - NUMTODSINTERVAL(2, 'HOUR'),
               v_extra_msg_tipo,
               CASE
                   WHEN v_extra_msg_tipo = 'LEMBRETE_3H' THEN 'Lembrete enviado 3h antes.'
                   ELSE 'Confirmacao automatica enviada 2h antes.'
               END
        FROM dual
        WHERE NOT EXISTS (
            SELECT 1 FROM T_TDSPW_PGR_MENSAGEM_AUTOMATICA m
            WHERE m.id_consulta = v_consulta_id
              AND m.tipo_mensagem = v_extra_msg_tipo
        );

        IF v_tipo_consulta = 'TELECONSULTA' THEN
            INSERT INTO T_TDSPW_PGR_ACESSO_TELECONSULTA (id_consulta, horario_acesso, resultado)
            SELECT v_consulta_id,
                   disp_rec.data_hora - NUMTODSINTERVAL(10, 'MINUTE'),
                   'SUCESSO'
            FROM dual
            WHERE NOT EXISTS (
                SELECT 1 FROM T_TDSPW_PGR_ACESSO_TELECONSULTA a
                WHERE a.id_consulta = v_consulta_id
                  AND a.horario_acesso = disp_rec.data_hora - NUMTODSINTERVAL(10, 'MINUTE')
            );

            INSERT INTO T_TDSPW_PGR_ACESSO_TELECONSULTA (id_consulta, horario_acesso, resultado)
            SELECT v_consulta_id,
                   disp_rec.data_hora - NUMTODSINTERVAL(5, 'MINUTE'),
                   CASE WHEN MOD(v_inserted, 3) = 0 THEN 'FALHA' ELSE 'SUCESSO' END
            FROM dual
            WHERE NOT EXISTS (
                SELECT 1 FROM T_TDSPW_PGR_ACESSO_TELECONSULTA a
                WHERE a.id_consulta = v_consulta_id
                  AND a.horario_acesso = disp_rec.data_hora - NUMTODSINTERVAL(5, 'MINUTE')
            );
        ELSE
            INSERT INTO T_TDSPW_PGR_ACESSO_TELECONSULTA (id_consulta, horario_acesso, resultado)
            SELECT v_consulta_id,
                   disp_rec.data_hora - NUMTODSINTERVAL(15, 'MINUTE'),
                   'SUCESSO'
            FROM dual
            WHERE MOD(v_inserted, 4) = 0
              AND NOT EXISTS (
                    SELECT 1 FROM T_TDSPW_PGR_ACESSO_TELECONSULTA a
                    WHERE a.id_consulta = v_consulta_id
              );
        END IF;

        IF v_status_consulta = 'REALIZADA' THEN
            v_feedback_nota := MOD(v_inserted, 5) + 1;
            INSERT INTO T_TDSPW_PGR_FEEDBACK_CONSULTA (id_consulta, nota, comentario, criado_em)
            SELECT v_consulta_id,
                   v_feedback_nota,
                   'Feedback automatico para consulta realizada.',
                   SYSTIMESTAMP
            FROM dual
            WHERE NOT EXISTS (
                SELECT 1 FROM T_TDSPW_PGR_FEEDBACK_CONSULTA f
                WHERE f.id_consulta = v_consulta_id
            );
        END IF;

        v_inserted := v_inserted + 1;
    END LOOP;
END;
/

-----------------------------------------------------------------
-- Finalizacao da carga
-----------------------------------------------------------------
COMMIT;




