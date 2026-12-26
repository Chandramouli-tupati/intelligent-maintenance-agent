# Intelligent Maintenance Agent

## Project Overview

The Intelligent Maintenance Agent is a Python-based application designed to process industrial equipment maintenance complaints using Google Gemini.

The application accepts natural-language maintenance complaints, corrects informal descriptions, classifies reported faults, assigns maintenance priorities, and generates structured JSON.

Processed complaints are validated using Pydantic and stored in a SQLite database.

## Technologies Used

- Python 3.10+
- Google Gemini API
- Google Gen AI Python SDK
- Pydantic
- SQLite
- python-dotenv
- Git

## Features

### 1. Natural Language Complaint Processing

Accepts maintenance complaints entered through the terminal.

### 2. Complaint Correction

Uses Google Gemini to rewrite informal complaints into clear, professional maintenance descriptions while preserving their original meaning.

### 3. Complaint Classification

Classifies maintenance complaints into exactly one of four categories:

- **Electrical:** Electrical components, wiring and power-related faults.
- **Mechanical:** Belts, bearings, gears and mechanical faults.
- **Sensor:** Sensor malfunctions and incorrect readings.
- **Unknown:** Complaints without sufficient evidence to identify a specific category.

### 4. Priority Assignment

Assigns one of three priority levels:

- **High:** Serious safety risks, critical faults or equipment shutdown.
- **Medium:** Equipment malfunctions requiring maintenance attention.
- **Low:** Minor, non-critical maintenance issues.

### 5. Structured JSON Output

Generates JSON containing:

- `complaint`
- `category`
- `priority`

Pydantic validates the returned data structure and permitted values.

### 6. SQLite Database Storage

Stores processed maintenance complaints in a local SQLite database.

Each record contains:

- Unique complaint ID
- Corrected complaint
- Category
- Priority
- Creation timestamp

## Project Structure

    opsflo-task-1/
    |
    |-- main.py
    |-- classifier.py
    |-- database.py
    |-- models.py
    |-- prompt.py
    |
    |-- database/
    |   |-- complaint_management.db
    |
    |-- outputs/
    |   |-- sample_output.json
    |
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |-- .env

Note: The local database and .env file are excluded from version control.

## File Descriptions

### main.py

The application entry point.

Responsibilities:

- Accept user complaints.
- Validate user input.
- Call the classification module.
- Display structured JSON.
- Save validated results to SQLite.
- Handle application errors.

### classifier.py

Handles Google Gemini integration.

Responsibilities:

- Load Gemini configuration.
- Initialise the Gemini client.
- Send complaints to Gemini.
- Request structured JSON.
- Validate the response using Pydantic.

### models.py

Defines the `ComplaintClassification` Pydantic model.

Validates:

- Complaint text
- Category
- Priority

### prompt.py

Contains instructions for:

- Complaint understanding
- Grammar correction
- Fault classification
- Priority assessment
- Ambiguous complaint handling
- JSON formatting

### database.py

Handles SQLite operations.

Functions include:

- `get_connection()`
- `initialize_database()`
- `save_complaint()`

## Prerequisites

Before running the application, ensure you have:

- Python 3.10 or later
- Git
- A Google Gemini API key
- An internet connection

## Installation

### Step 1: Clone the Repository

Clone the GitHub repository using its URL:

    git clone <repository-url>

### Step 2: Navigate to the Project Directory

    cd opsflo-task-1

### Step 3: Create a Virtual Environment

    python -m venv .venv

### Step 4: Activate the Virtual Environment

Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

Windows Command Prompt:

    .venv\Scripts\activate.bat

Linux/macOS:

    source .venv/bin/activate

### Step 5: Install Dependencies

    python -m pip install -r requirements.txt

## Environment Configuration

Create a `.env` file in the root project directory.

Add the following environment variables:

    GEMINI_API_KEY=your_private_api_key
    GEMINI_MODEL=gemini-3.8-flash

Replace the API key placeholder with your own Gemini API key.

The `.env` file must not be uploaded to GitHub.

## Running the Application

Run the following command from the project directory:

    python main.py

The application prompts the user to enter a maintenance complaint.

The complaint is sent to Google Gemini for processing.

The validated classification is displayed as JSON and stored in SQLite.

## Example Input

    The conveyor roller is vibrating heavily, and the temperature sensor is reporting incorrect readings.

## Example Output

    {
        "complaint": "The conveyor roller is vibrating heavily, and the temperature sensor is reporting incorrect readings.",
        "category": "Unknown",
        "priority": "Medium"
    }

This example demonstrates a complaint involving two independent fault categories.

Additional sample outputs are available in:

    outputs/sample_output.json

## Database

The application uses SQLite for persistent complaint storage.

Database location:

    database/complaint_management.db

Table name:

    COMPLAINTS_DATA

### Database Schema

| Column | Data Type | Description