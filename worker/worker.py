import os
import time
import redis
import psycopg2

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    decode_responses=True,
    socket_timeout=None
)

while True:
    try:
        vote = redis_client.blpop("votes", timeout=5)

        if vote:
            _, value = vote

            conn = psycopg2.connect(
                host=os.getenv("POSTGRES_HOST", "postgres"),
                database=os.getenv("POSTGRES_DB", "voting"),
                user=os.getenv("POSTGRES_USER", "voting"),
                password=os.getenv("POSTGRES_PASSWORD", "votingpass")
            )

            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO votes (choice) VALUES (%s)",
                (value,)
            )

            conn.commit()
            cursor.close()
            conn.close()

            print(f"Processed vote: {value}", flush=True)

    except Exception as e:
        print(f"Worker error: {e}", flush=True)
        time.sleep(2)
