-- Database initialization script
-- Required extensions to use UUIDs

-- For UUID generation (useful if you use @default(uuid()))
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE SCHEMA IF NOT EXISTS dev;
CREATE SCHEMA IF NOT EXISTS qa;
CREATE SCHEMA IF NOT EXISTS prd;
