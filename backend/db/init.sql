CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  phone TEXT,
  language TEXT
);

CREATE TABLE farms (
  id SERIAL PRIMARY KEY,
  user_id INT,
  location TEXT,
  soil_type TEXT
);

CREATE TABLE sensor_data (
  time TIMESTAMPTZ NOT NULL,
  farm_id INT,
  moisture FLOAT,
  temperature FLOAT
);

SELECT create_hypertable('sensor_data', 'time');
