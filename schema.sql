-- Agro Farmer Based Management System database schema
CREATE TABLE IF NOT EXISTS farmers (
    farmer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT,
    village TEXT NOT NULL,
    land_acres REAL DEFAULT 0 CHECK (land_acres >= 0),
    crop TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

-- Example query: view all farmer records
SELECT * FROM farmers ORDER BY farmer_id DESC;

-- Example query: find farmers growing wheat
SELECT * FROM farmers WHERE crop = 'Wheat';

-- Example query: count farmers in each village
SELECT village, COUNT(*) AS farmer_count
FROM farmers
GROUP BY village
ORDER BY farmer_count DESC;
