-- =====================================================================
--  db_portfolio.sql  ·  Database MySQL ba Website Portofóliu Pessoál
--  Tabela sira ne'e hanesan ho modelu Django iha portfolio/models.py
-- =====================================================================
CREATE DATABASE IF NOT EXISTS db_portfolio
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
USE db_portfolio;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS portfolio_contactmessage;
DROP TABLE IF EXISTS portfolio_experience;
DROP TABLE IF EXISTS portfolio_project;
DROP TABLE IF EXISTS portfolio_skill;
DROP TABLE IF EXISTS portfolio_education;
DROP TABLE IF EXISTS portfolio_profile;
SET FOREIGN_KEY_CHECKS = 1;

-- 1. Profile --------------------------------------------------------
CREATE TABLE portfolio_profile (
  id                BIGINT       NOT NULL AUTO_INCREMENT,
  full_name         VARCHAR(120) NOT NULL,
  title             VARCHAR(120) NOT NULL,
  photo             VARCHAR(100) NOT NULL DEFAULT '',
  short_intro       VARCHAR(255) NOT NULL,
  biography         LONGTEXT     NOT NULL,
  birth_date        DATE         NULL,
  birth_place       VARCHAR(120) NOT NULL DEFAULT '',
  email             VARCHAR(254) NOT NULL,
  phone             VARCHAR(40)  NOT NULL DEFAULT '',
  about_description LONGTEXT     NOT NULL,
  github            VARCHAR(200) NOT NULL DEFAULT '',
  linkedin          VARCHAR(200) NOT NULL DEFAULT '',
  facebook          VARCHAR(200) NOT NULL DEFAULT '',
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 2. Education ------------------------------------------------------
CREATE TABLE portfolio_education (
  id             BIGINT            NOT NULL AUTO_INCREMENT,
  institution    VARCHAR(150)      NOT NULL,
  level          VARCHAR(40)       NOT NULL,
  field_of_study VARCHAR(150)      NOT NULL DEFAULT '',
  start_year     SMALLINT UNSIGNED NOT NULL,
  end_year       SMALLINT UNSIGNED NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 3. Skill ----------------------------------------------------------
CREATE TABLE portfolio_skill (
  id       BIGINT            NOT NULL AUTO_INCREMENT,
  name     VARCHAR(60)       NOT NULL,
  category VARCHAR(20)       NOT NULL DEFAULT 'Other',
  level    SMALLINT UNSIGNED NOT NULL DEFAULT 50,
  PRIMARY KEY (id),
  CONSTRAINT chk_skill_level CHECK (level BETWEEN 0 AND 100)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 4. Project --------------------------------------------------------
CREATE TABLE portfolio_project (
  id           BIGINT       NOT NULL AUTO_INCREMENT,
  title        VARCHAR(150) NOT NULL,
  description  LONGTEXT     NOT NULL,
  image        VARCHAR(100) NOT NULL DEFAULT '',
  technologies VARCHAR(255) NOT NULL,
  link         VARCHAR(200) NOT NULL DEFAULT '',
  created_at   DATETIME(6)  NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 5. Experience (opsionál) -----------------------------------------
CREATE TABLE portfolio_experience (
  id          BIGINT       NOT NULL AUTO_INCREMENT,
  institution VARCHAR(150) NOT NULL,
  position    VARCHAR(120) NOT NULL,
  start_date  DATE         NOT NULL,
  end_date    DATE         NULL,
  description LONGTEXT     NOT NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 6. ContactMessage -------------------------------------------------
CREATE TABLE portfolio_contactmessage (
  id         BIGINT       NOT NULL AUTO_INCREMENT,
  name       VARCHAR(120) NOT NULL,
  email      VARCHAR(254) NOT NULL,
  subject    VARCHAR(200) NOT NULL,
  message    LONGTEXT     NOT NULL,
  created_at DATETIME(6)  NOT NULL DEFAULT CURRENT_TIMESTAMP(6),
  is_read    TINYINT(1)   NOT NULL DEFAULT 0,
  PRIMARY KEY (id),
  KEY idx_contact_is_read (is_read)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- =====================================================================
--  DADUS EZEMPLU (opsionál — troka liu dashboard)
-- =====================================================================
INSERT INTO portfolio_profile
 (full_name, title, photo, short_intro, biography, birth_date, birth_place, email, phone, about_description, github, linkedin, facebook)
VALUES
 ('Ita-nia Naran Kompletu', 'Estudante Engenharia Informática · Web Developer', 'profile/foto_perfil.jpg',
  'Ha''u dezenvolve website no aplikasaun web ho Python Django no MySQL.',
  'Ha''u estudante Engenharia Informática iha Universidade Nacional Timor Lorosa''e (UNTL).',
  NULL, 'Dili, Timor-Leste', 'ita@example.com', '+670 7700 0000',
  'Troka testu ida-ne''e iha Dashboard > Perfil.', '', '', '');

INSERT INTO portfolio_education (institution, level, field_of_study, start_year, end_year) VALUES
 ('Universidade Nacional Timor Lorosa''e (UNTL)', 'Licenciatura (S1)', 'Engenharia Informática', 2023, NULL),
 ('Eskola Sekundáriu Jerál', 'Ensino Sekundáriu', 'Siénsia Naturais', 2020, 2023);

INSERT INTO portfolio_skill (name, category, level) VALUES
 ('Python','Backend',80), ('Django','Backend',75), ('PHP','Backend',60),
 ('HTML','Frontend',90), ('CSS','Frontend',80), ('JavaScript','Frontend',70),
 ('MySQL','Database',75);

INSERT INTO portfolio_project (title, description, image, technologies, link) VALUES
 ('Website Portofóliu Pessoál', 'Website portofóliu ho Django, MySQL, Bootstrap 5 no dashboard admin.', '', 'Python, Django, MySQL, Bootstrap', '');

INSERT INTO portfolio_experience (institution, position, start_date, end_date, description) VALUES
 ('Laboratóriu Informátika UNTL', 'Asistente Laboratóriu', '2025-03-01', NULL, 'Ajuda estudante iha pratika programasaun.');

-- =====================================================================
--  KONSULTA UTIL
-- =====================================================================
-- SELECT * FROM portfolio_contactmessage WHERE is_read = 0 ORDER BY created_at DESC;
-- SELECT category, COUNT(*) AS total, AVG(level) AS media FROM portfolio_skill GROUP BY category;
