from contextlib import closing

import psycopg2

from database.db_config import params


class DBManager:
    """Класс для взаимодействия с базой данных PostgreSQL."""

    def get_countries_and_aeroplanes_count(self) -> list:
        """Получает список всех стран и количество самолетов в их воздушных пространствах."""

        with closing(psycopg2.connect(**params)) as conn:
            with conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        SELECT countries.name, COUNT(aeroplanes.id) AS aeroplanes_count
                        FROM countries
                        LEFT JOIN aeroplanes ON countries.id=aeroplanes.country_id
                        GROUP BY countries.id, countries.name;
                        """)
                    return cur.fetchall()

    def get_all_aeroplanes(self) -> list:
        """Получает список всех воздушных судов."""

        with closing(psycopg2.connect(**params)) as conn:
            with conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT * FROM aeroplanes")
                    return cur.fetchall()

    def get_avg_speed(self) -> float | None:
        """Получает среднюю скорость по самолетам."""

        with closing(psycopg2.connect(**params)) as conn:
            with conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        SELECT AVG(velocity) AS avg_velocity
                        FROM aeroplanes;
                        """)
                    return cur.fetchone()[0]

    def get_aeroplanes_with_higher_speed(self) -> list:
        """Получает список всех самолетов, у которых скорость выше средней."""

        with closing(psycopg2.connect(**params)) as conn:
            with conn:
                with conn.cursor() as cur:
                    cur.execute("""
                        SELECT *
                        FROM aeroplanes
                        WHERE velocity > (
                            SELECT AVG(velocity)
                            FROM aeroplanes
                        )
                        """)
                    return cur.fetchall()

    def get_aeroplanes_with_keyword(self, symbols: str) -> list:
        """Получает список всех самолетов, в позывном которых содержатся переданные в метод символы."""

        with closing(psycopg2.connect(**params)) as conn:
            with conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "SELECT * FROM aeroplanes WHERE callsign LIKE %s",
                        (f"%{symbols}%",),
                    )
                    return cur.fetchall()
