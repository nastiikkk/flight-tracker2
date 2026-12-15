from contextlib import closing

import psycopg2

from database.db_config import params
from aeroplane.aeroplane_class import Aeroplane
from aeroplane.api_classes import api


def insert_countries() -> None:
    """Добавляет страны в таблицу countries."""

    countries = [
        ("Japan",),
        ("Thailand",),
        ("Canada",),
        ("USA",),
        ("Italy",),
        ("Norway",),
        ("Sweden",),
        ("Finland",),
        ("Germany",),
        ("Russia",),
    ]
    with closing(psycopg2.connect(**params)) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.executemany(
                    """
                    INSERT INTO countries (name)
                    VALUES (%s)
                    """,
                    countries,
                )


def get_countries() -> list:
    """Получает список всех стран из базы данных."""

    with closing(psycopg2.connect(**params)) as conn:
        with conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, name FROM countries")

                return cur.fetchall()


def insert_aeroplanes(countries: list) -> None:
    """Добавляет полученные данные о самолётах в таблицу aeroplanes."""

    with closing(psycopg2.connect(**params)) as conn:
        with conn:
            with conn.cursor() as cur:

                for id, country in countries:
                    data = api.get_aeroplanes(country)

                    data_list = Aeroplane.cast_to_object_list(data)
                    for aeroplane in data_list:

                        cur.execute(
                            """
                            INSERT INTO aeroplanes (callsign, origin_country, velocity, baro_altitude, country_id)
                            VALUES (%s, %s, %s, %s, %s)
                            """,
                            (
                                aeroplane.callsign,
                                aeroplane.origin_country,
                                aeroplane.velocity,
                                aeroplane.baro_altitude,
                                id,
                            ),
                        )
