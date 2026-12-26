
# Video Game Store API

[Español](README.es.md)

This project is a video game store API that responds to HTTP requests. It includes user registration, login, and token-based authentication. It also handles errors in JSON format using appropriate HTTP status codes. In addition, it includes tests written with pytest.

For example, the API returns:

- **401** if you do not send a token, if the token is invalid or has expired, or if the email or password is incorrect.
- **404** if you look for a product that does not exist.
- **409** if the email or product name is already in use.
- **422** if you send invalid data, such as a price of 0 or an ID that is not a number.
- **500** if something goes wrong on the server. The response includes an `id_error`, which is also recorded in the log to help identify what went wrong.

## Stack

- **Python**
- **FastAPI**
- **SQLAlchemy**
- **PostgreSQL**
- **pytest**
- **bcrypt**
- **PyJWT**
- **Uvicorn**

## Endpoints

| Method | Route | Description | Requires a token |
|--------|-------|-------------|------------------|
| POST | `/usuarios` | Register a new user | No |
| POST | `/login` | Log in and return a token | No |
| GET | `/perfil` | Display your account information | Yes |
| GET | `/productos` | List all products | No |
| GET | `/productos/{id}` | Retrieve a product by its ID | No |
| POST | `/productos` | Add a new product | Yes |
| PUT | `/productos/{id}` | Replace all the data of a product | Yes |
| PATCH | `/productos/{id}` | Update only the provided product data | Yes |
| DELETE | `/productos/{id}` | Delete a product | Yes |

For endpoints that require a token, first log in and include the returned `access_token` in the `Authorization: Bearer <token>` header. The token expires after 30 minutes.

Prices are stored in cents: `9000` represents $90.00.

## Prerequisites

- Docker with Docker Compose
- Python 3.10 or higher, only to run the tests

## Installation

1. Clone this repository and enter the directory:

   ```bash
   git clone https://github.com/iamagustn/tienda-videojuegos-api
   cd tienda-videojuegos-api
   ```

2. Copy the `.env.example` file, name the copy `.env`, and fill it in:

   - `POSTGRES_PASSWORD`: the password for the database that Docker creates.
   - `LLAVE`: a long, random string used to sign tokens. You can generate one by running `python -c "import secrets; print(secrets.token_hex(32))"`.

   The other variables are only needed to run the tests.

## How to run it

From the project directory, run:

```bash
docker compose up --build
```

This starts the database and the API. When the API container starts, Alembic creates or updates the tables, so you do not need to create them yourself.

The API will be running at http://127.0.0.1:8000.

If you go to http://127.0.0.1:8000/docs, you can view all the endpoints and test those that do not require a token directly from your browser.

For endpoints that require a token, use Postman, Thunder Client, or a similar tool, since the documentation page in this project does not send the `Authorization` header.

## How to run the tests

The tests run outside Docker. Create a virtual environment and activate it:

```bash
python -m venv venv
```

Windows:

```bat
venv\Scripts\activate
```

Linux or macOS:

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements-dev.txt
```

The tests need a database called `tienda_test`. They create and drop its tables, but not the database itself. With the Docker database running, you can create it with:

```bash
docker compose exec db createdb -U postgres tienda_test
```

Then, in `.env`, set `DB_USER=postgres`, `DB_PORT=5433`, and `DB_PASSWORD` to the same value as `POSTGRES_PASSWORD`.

Now run:

```bash
pytest -v
```

The tests verify, for example, that users cannot access their profiles without a token, that requests for nonexistent products return a 404 status code, and that invalid IDs return a 422 status code. Since they use `tienda_test`, the data in the `tienda` database remains unaffected.
