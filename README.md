# Profile API with Dynamic Cat Fact

This project is a simple RESTful API built with Python and FastAPI. It provides a `/me` endpoint that returns a JSON object with personal information and a random cat fact fetched from an external API.

## Features

-   **GET /me endpoint:** Returns a JSON response with profile data.
-   **Dynamic Cat Facts:** Integrates with the [Cat Facts API](https://catfact.ninja/fact) to provide a new fact with each request.
-   **Dynamic Timestamp:** Includes the current UTC time in ISO 8601 format, updated on every request.
-   **CORS Enabled:** Configured with CORS middleware to allow requests only from specified origins via environment variables (defaults to localhost).

## Response Structure

The `/me` endpoint returns a JSON object with the following structure:

```json
{
    "status": "success",
    "user": {
        "email": "<your email from .env>",
        "name": "<your name from .env>",
        "stack": "<your stack from .env>"
    },
    "timestamp": "<current UTC time in ISO 8601 format>",
    "fact": "<random cat fact from Cat Facts API>"
}
```

## Setup and Installation

### Prerequisites

-   Python 3.8+
-   pip

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/Ukeme-Edet/hng-s1-v1.git
    cd hng-s1-v1
    ```

2.  **Create and configure the environment variables:**

    Create a `.env` file in the root of the project by copying the example file:
    ```bash
    cp .env.example .env
    ```
    Update the `.env` file with your personal information.

3.  **Create and activate a virtual environment (recommended):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

4.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

To run the application locally, use the following command:

```bash
uvicorn main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

You can access the API documentation at `http://127.0.0.1:8000/docs`.

## Environment Variables

This project uses environment variables to configure the application. Create a `.env` file in the root directory and add the following variables:

```
ALLOWED_ORIGINS=http://localhost,http://127.0.0.1
USER_EMAIL=your_email@example.com
USER_NAME=Your Name
USER_STACK=Your Stack
```

- `ALLOWED_ORIGINS`: A comma-separated list of allowed origins for CORS.
- `USER_EMAIL`: Your email address.
- `USER_NAME`: Your full name.
- `USER_STACK`: Your technology stack.
