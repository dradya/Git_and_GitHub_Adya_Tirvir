
import os
import json
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-me")

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data.json"

# MongoDB Atlas configuration
username = os.getenv("MONGO_USERNAME")
password = os.getenv("MONGO_PASSWORD")
cluster = os.getenv("MONGO_CLUSTER")

client = None
collection = None

if username and password and cluster:
    try:
        from urllib.parse import quote_plus

        mongo_uri = (
            f"mongodb+srv://{quote_plus(username)}:"
            f"{quote_plus(password)}@{cluster}/"
            f"?retryWrites=true&w=majority"
        )

        client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
        client.admin.command("ping")

        database = client["flask_assignment"]
        collection = database["submissions"]

        print("MongoDB Atlas connected successfully!")

    except PyMongoError as error:
        print(f"MongoDB connection failed: {error}")


# Task 1: JSON API Route
@app.route("/api")
def api():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        return jsonify(data)

    except (FileNotFoundError, json.JSONDecodeError):
        return jsonify({"error": "Unable to read JSON data"}), 500


# Homepage with submission form
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("All fields are required.", "error")
            return render_template("index.html"), 400

        if collection is None:
            flash("Database is unavailable. Please try again later.", "error")
            return render_template("index.html"), 503

        submission = {
            "name": name,
            "email": email,
            "message": message
        }

        try:
            collection.insert_one(submission)
            return redirect(url_for("success"))

        except PyMongoError as error:
            app.logger.error("MongoDB insertion failed: %s", error)
            flash("Unable to submit your data. Please try again.", "error")
            return render_template("index.html"), 500

    return render_template("index.html")


# Task 3: To-Do item submission API
@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    item_name = request.form.get("itemName", "").strip()
    item_description = request.form.get("itemDescription", "").strip()

    if not item_name or not item_description:
        return jsonify({
            "success": False,
            "message": "Item name and description are required."
        }), 400

    if collection is None:
        return jsonify({
            "success": False,
            "message": "Database is unavailable."
        }), 503

    todo_item = {
        "itemName": item_name,
        "itemDescription": item_description
    }

    try:
        database = client["flask_assignment"]
        todo_collection = database["todo_items"]
        result = todo_collection.insert_one(todo_item)

        return jsonify({
            "success": True,
            "message": "To-Do item saved successfully.",
            "itemId": str(result.inserted_id)
        }), 201

    except PyMongoError as error:
        app.logger.error("To-Do insertion failed: %s", error)
        return jsonify({
            "success": False,
            "message": "Unable to save the To-Do item."
        }), 500


# Success page
@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)
