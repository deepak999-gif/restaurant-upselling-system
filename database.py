import json
import sqlite3
import uuid
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path


DB_PATH = Path("restaurant_analytics.db")


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with closing(get_connection()) as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                table_session_id TEXT NOT NULL,
                selected_original_dishes TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS recommendation_events (
                event_id TEXT PRIMARY KEY,
                order_id TEXT NOT NULL,
                table_session_id TEXT NOT NULL,
                selected_original_dishes TEXT NOT NULL,
                recommendation_shown TEXT NOT NULL,
                recommendation_accepted INTEGER NOT NULL DEFAULT 0,
                recommended_item_price REAL NOT NULL,
                free_item_offered TEXT NOT NULL,
                shown_at TEXT NOT NULL,
                accepted_at TEXT,
                FOREIGN KEY (order_id) REFERENCES orders(order_id)
            );
            """
        )
        connection.commit()


def create_or_update_order(selected_original_dishes, table_session_id, order_id=None):
    timestamp = utc_now()
    dishes_json = json.dumps(selected_original_dishes)
    resolved_order_id = order_id or str(uuid.uuid4())

    with closing(get_connection()) as connection:
        existing = connection.execute(
            "SELECT order_id FROM orders WHERE order_id = ?",
            (resolved_order_id,),
        ).fetchone()

        if existing:
            connection.execute(
                """
                UPDATE orders
                SET table_session_id = ?, selected_original_dishes = ?, updated_at = ?
                WHERE order_id = ?
                """,
                (table_session_id, dishes_json, timestamp, resolved_order_id),
            )
        else:
            connection.execute(
                """
                INSERT INTO orders (order_id, table_session_id, selected_original_dishes, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (resolved_order_id, table_session_id, dishes_json, timestamp, timestamp),
            )

        connection.commit()

    return resolved_order_id


def log_recommendation_shown(order_id, table_session_id, selected_original_dishes, recommendation):
    event_id = str(uuid.uuid4())
    with closing(get_connection()) as connection:
        connection.execute(
            """
            INSERT INTO recommendation_events (
                event_id,
                order_id,
                table_session_id,
                selected_original_dishes,
                recommendation_shown,
                recommendation_accepted,
                recommended_item_price,
                free_item_offered,
                shown_at
            )
            VALUES (?, ?, ?, ?, ?, 0, ?, ?, ?)
            """,
            (
                event_id,
                order_id,
                table_session_id,
                json.dumps(selected_original_dishes),
                recommendation["addon"],
                recommendation["addon_price"],
                recommendation["free_item"],
                utc_now(),
            ),
        )
        connection.commit()

    return event_id


def set_recommendation_acceptance(event_id, accepted):
    accepted_at = utc_now() if accepted else None
    with closing(get_connection()) as connection:
        connection.execute(
            """
            UPDATE recommendation_events
            SET recommendation_accepted = ?, accepted_at = ?
            WHERE event_id = ?
            """,
            (1 if accepted else 0, accepted_at, event_id),
        )
        connection.commit()


def analytics_summary():
    with closing(get_connection()) as connection:
        summary = connection.execute(
            """
            SELECT
                COUNT(*) AS shown_count,
                SUM(CASE WHEN recommendation_accepted = 1 THEN 1 ELSE 0 END) AS accepted_count,
                COALESCE(SUM(CASE WHEN recommendation_accepted = 1 THEN recommended_item_price ELSE 0 END), 0) AS generated_revenue
            FROM recommendation_events
            """
        ).fetchone()

    shown_count = summary["shown_count"] or 0
    accepted_count = summary["accepted_count"] or 0
    generated_revenue = summary["generated_revenue"] or 0
    acceptance_rate = (accepted_count / shown_count * 100) if shown_count else 0

    return {
        "recommendations_shown": shown_count,
        "recommendations_accepted": accepted_count,
        "acceptance_rate": round(acceptance_rate, 2),
        "generated_revenue": round(generated_revenue, 2),
        "platform_fee_at_10_percent": round(generated_revenue * 0.10, 2),
    }


def list_orders():
    with closing(get_connection()) as connection:
        rows = connection.execute(
            """
            SELECT order_id, table_session_id, selected_original_dishes, created_at, updated_at
            FROM orders
            ORDER BY created_at DESC
            """
        ).fetchall()

    return [dict(row) for row in rows]


def list_recommendation_events():
    with closing(get_connection()) as connection:
        rows = connection.execute(
            """
            SELECT
                event_id,
                order_id,
                table_session_id,
                selected_original_dishes,
                recommendation_shown,
                recommendation_accepted,
                recommended_item_price,
                free_item_offered,
                shown_at,
                accepted_at
            FROM recommendation_events
            ORDER BY shown_at DESC
            """
        ).fetchall()

    return [dict(row) for row in rows]
