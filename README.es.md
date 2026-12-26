
# Tienda de Videojuegos API

[English](README.md)

Este proyecto es una API de una tienda de videojuegos que responde a peticiones HTTP. Cuenta con registro de usuarios, login y autenticación con token, y maneja los errores siempre en formato JSON con status codes coherentes con los errores que ocurren. Además cuenta con pruebas hechas con pytest.

Por ejemplo, la API responde:

- **401** si no mandas el token, si es inválido o ya expiró, o si el correo o la contraseña son incorrectos.
- **404** si el producto que buscas no existe.
- **409** si el correo o el nombre del producto ya están en uso.
- **422** si mandas datos inválidos, como un precio en 0 o un id que no es número.
- **500** si algo falla dentro del servidor. La respuesta trae un `id_error`, que también queda en el log para poder encontrar qué pasó.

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

| Método | Ruta | Qué hace | Requiere token |
|--------|------|----------|----------------|
| POST | `/usuarios` | Registra un usuario nuevo | No |
| POST | `/login` | Inicia sesión y te devuelve un token | No |
| GET | `/perfil` | Muestra los datos de tu cuenta | Sí |
| GET | `/productos` | Lista todos los productos | No |
| GET | `/productos/{id}` | Muestra un producto por su id | No |
| POST | `/productos` | Agrega un producto nuevo | Sí |
| PUT | `/productos/{id}` | Reemplaza todos los datos de un producto | Sí |
| PATCH | `/productos/{id}` | Cambia solo los datos que le mandes de un producto | Sí |
| DELETE | `/productos/{id}` | Elimina un producto | Sí |

Para las rutas que piden token, primero haz login y manda el `access_token` que te devuelve en la cabecera `Authorization: Bearer <token>`. El token dura 30 minutos.

Los precios se manejan en centavos: `9000` son $90.00.

## Requisitos previos

- Docker con Docker Compose
- Python 3.10 o superior, solo para correr las pruebas

## Instalación

1. Clona el repositorio y entra a la carpeta:

   ```bash
   git clone https://github.com/iamagustn/tienda-videojuegos-api
   cd tienda-videojuegos-api
   ```

2. Copia el archivo `.env.example`, renómbralo a `.env` y llénalo:

   - `POSTGRES_PASSWORD`: la contraseña de la base de datos que crea Docker.
   - `LLAVE`: una cadena larga y aleatoria que se usa para firmar los tokens. Puedes generar una con `python -c "import secrets; print(secrets.token_hex(32))"`.

   Las demás variables solo hacen falta para correr las pruebas.

## Cómo levantarlo

Desde la carpeta del proyecto, ejecuta:

```bash
docker compose up --build
```

Esto levanta la base de datos y la API. Al arrancar el contenedor de la API, Alembic crea o actualiza las tablas, así que no tienes que crearlas a mano.

La API queda corriendo en http://127.0.0.1:8000. Si entras a http://127.0.0.1:8000/docs puedes ver todos los endpoints y probar desde el navegador los que no piden token. Para los que sí lo piden usa Postman, Thunder Client o algo parecido, porque esa página no manda la cabecera `Authorization`.

## Cómo correr las pruebas

Las pruebas corren fuera de Docker. Crea un entorno virtual:

```bash
python -m venv venv
```

Y actívalo: en Windows con `venv\Scripts\activate` y en Linux o Mac con `source venv/bin/activate`.

Instala las dependencias:

```bash
pip install -r requirements-dev.txt
```

Las pruebas necesitan una base llamada `tienda_test`. Ellas crean y borran sus tablas, pero no la base. Con la base de Docker corriendo, puedes crearla con:

```bash
docker compose exec db createdb -U postgres tienda_test
```

Después, en `.env`, pon `DB_USER=postgres`, `DB_PORT=5433` y en `DB_PASSWORD` la misma contraseña que en `POSTGRES_PASSWORD`.

Ahora ejecuta:

```bash
pytest -v
```

Las pruebas revisan, por ejemplo, que no te deje ver tu perfil sin token, que un producto que no existe responda 404 y que los ids inválidos respondan 422. Como usan `tienda_test`, no tocan los datos de la base `tienda`.
