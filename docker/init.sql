-- EngAI — PostgreSQL boshlang'ich sozlash
-- Docker birinchi marta ishga tushganda bajariladi

-- UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Til sozlash
SET client_encoding = 'UTF8';

-- Foydalanuvchi huquqlari
GRANT ALL PRIVILEGES ON DATABASE engai_db TO engai;

-- Log
DO $$
BEGIN
    RAISE NOTICE 'EngAI DB tayyor! ✅';
END $$;
