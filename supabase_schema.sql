-- Supabase Schema Placeholder

CREATE TABLE IF NOT EXISTS clients (
    id UUID PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL
);

-- Note: This is a placeholder for the 6 tables and RLS policies required.