# Flask and MongoDB Atlas Assignment

**Submitted by:** Adya Tirvir  
**Course:** Computer Engineering

## Project Overview

This project is a web application developed using Python Flask and MongoDB Atlas. It allows users to submit information through a web form and stores the submitted data in a MongoDB database.

The application also provides a JSON API endpoint that reads and returns records from a local JSON file.

## Technologies Used

- Python 3.12.3
- Flask
- MongoDB Atlas
- PyMongo
- HTML5
- CSS3
- JSON
- Ubuntu 24.04 (WSL)

## Project Features

1. Displays a data submission form.
2. Accepts full name, email address, and message.
3. Stores submitted information in MongoDB Atlas.
4. Redirects to a success page after successful submission.
5. Displays validation errors on the same page without redirecting.
6. Provides a `/api` endpoint that returns JSON data from `data.json`.

## Project Structure

```text
Flask_and_MongoDB_Adya_Tirvir/
├── app.py
├── data.json
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── screenshots/
├── static/
│   └── style.css
└── templates/
    ├── index.html
    └── success.html
```

## Installation and Execution

1. Clone the repository:

   `git clone https://github.com/dradya/Flask_and_MongoDB_Adya_Tirvir`

2. Navigate into the project directory.

3. Create and activate a virtual environment:

   `python3.12 -m venv venv`

   `source venv/bin/activate`

4. Install dependencies:

   `pip install -r requirements.txt`

5. Create a `.env` file using `.env.example` and enter your MongoDB Atlas credentials.

6. Start the Flask application:

   `python app.py`

7. Open the application:

   `http://127.0.0.1:5000/`

## API Endpoint

**Endpoint:** `/api`

Returns the records stored in `data.json` in JSON format.

## Testing Results

- MongoDB Atlas connection: Successful
- Form submission: Successful
- MongoDB document storage: Verified
- JSON API endpoint: Successful
- Empty form validation: Successful

## Screenshots

The `screenshots` directory contains evidence of the application interface, server execution, successful submission, MongoDB storage, API response, and error handling.

## GitHub Repository

https://github.com/dradya/Flask_and_MongoDB_Adya_Tirvir

## Security

Database credentials are stored in the local `.env` file. The `.env` file is excluded from version control. Use `.env.example` to configure the application locally.