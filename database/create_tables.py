from contextlib import closing

import psycopg2

from database.db_config import params


def create_tables() -> None:
    """Создаёт таблицы для хранения информации о странах и самолётах."""

    with closing(psycopg2.connect(**params)) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.execute("""
                    DROP TABLE IF EXISTS aeroplanes        
                """)

                cur.execute("""
                    DROP TABLE IF EXISTS countries         
                """)

                cur.execute("""
                    CREATE TABLE countries (
                        id SERIAL PRIMARY KEY,
                        name VARCHAR(100) NOT NULL UNIQUE
                    )
                """)

                cur.execute("""
                    CREATE TABLE aeroplanes (
                        id SERIAL PRIMARY KEY,
                        callsign VARCHAR(20),
                        origin_country VARCHAR(100),
                        velocity FLOAT,
                        baro_altitude FLOAT,
                        country_id INTEGER REFERENCES countries(id)
                    )             
                """)
