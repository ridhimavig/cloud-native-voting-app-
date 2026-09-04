from flask import Flask, request
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "localhost")

redis_client = redis.Redis(
    host=redis_host,
    port=6379,
    decode_responses=True
)


@app.route("/")
def home():
    return """
    <h1>Cloud-Native Voting App</h1>

    <form method="POST" action="/vote">
        <button name="vote" value="option-a">Option A</button>
        <button name="vote" value="option-b">Option B</button>
    </form>
    """


@app.route("/vote", methods=["POST"])
def vote():
    selected_vote = request.form["vote"]

    redis_client.rpush("votes", selected_vote)

    return f"Vote received: {selected_vote}"


@app.route("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
