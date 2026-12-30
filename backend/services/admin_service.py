from datetime import datetime, timedelta
from db_config import get_db_connection, adapt_query, is_postgres


def get_admin_overview():
    with get_db_connection() as connection:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM users")
        total_users = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM assessments")
        total_assessments = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM login_history")
        total_logins = cursor.fetchone()[0]

        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(
            adapt_query("SELECT COUNT(*) FROM user_sessions WHERE expires_at > ?"),
            (now_str,),
        )
        active_sessions = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM activity_history")
        total_activities = cursor.fetchone()[0]

        six_days_ago = (datetime.now() - timedelta(days=6)).strftime("%Y-%m-%d 00:00:00")

        if is_postgres():
            cursor.execute(
                """
                SELECT SUBSTRING(login_time, 1, 10) AS day, COUNT(*)
                FROM login_history
                WHERE login_time >= %s
                GROUP BY day
                ORDER BY day
                """,
                (six_days_ago,),
            )
            recent_logins = cursor.fetchall()

            cursor.execute(
                """
                SELECT SUBSTRING(date, 1, 10) AS day, COUNT(*)
                FROM assessments
                WHERE date >= %s
                GROUP BY day
                ORDER BY day
                """,
                (six_days_ago,),
            )
            recent_assessments = cursor.fetchall()
        else:
            cursor.execute(
                """
                SELECT substr(login_time, 1, 10) AS day, COUNT(*)
                FROM login_history
                WHERE login_time >= ?
                GROUP BY day
                ORDER BY day
                """,
                (six_days_ago,),
            )
            recent_logins = cursor.fetchall()

            cursor.execute(
                """
                SELECT substr(date, 1, 10) AS day, COUNT(*)
                FROM assessments
                WHERE date >= ?
                GROUP BY day
                ORDER BY day
                """,
                (six_days_ago,),
            )
            recent_assessments = cursor.fetchall()

        return {
            "total_users": total_users,
            "total_assessments": total_assessments,
            "total_logins": total_logins,
            "active_sessions": active_sessions,
            "total_activities": total_activities,
            "weekly_logins": [
                {"date": row[0], "count": row[1]}
                for row in recent_logins
            ],
            "weekly_assessments": [
                {"date": row[0], "count": row[1]}
                for row in recent_assessments
            ],
        }


def get_admin_users():
    with get_db_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                u.username,
                u.login_count,
                (
                    SELECT MAX(l.login_time)
                    FROM login_history l
                    WHERE l.username = u.username
                ) AS last_login
            FROM users u
            ORDER BY u.username
            """
        )
        users = cursor.fetchall()

        cursor.execute(
            """
            SELECT username, login_time
            FROM login_history
            ORDER BY login_time DESC
            LIMIT 100
            """
        )
        recent_logins = cursor.fetchall()

        return {
            "users": [
                {
                    "username": row[0],
                    "login_count": row[1],
                    "last_login": row[2],
                }
                for row in users
            ],
            "recent_logins": [
                {
                    "username": row[0],
                    "login_time": row[1],
                }
                for row in recent_logins
            ],
        }
