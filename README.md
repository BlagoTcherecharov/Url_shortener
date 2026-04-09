<div align="center">

# URL Shortener

A backend‑only URL shortener service built with **FastAPI**, using **PostgreSQL** for persistent storage and **Redis** for fast access to frequently requested URLs.
It includes a soft‑delete mechanism for inactive links and exposes two simple REST API endpoints for creating shortened URLs and retrieving their original targets.

Designed for clarity, performance and easy extension into a production‑ready service.

</div>


## ⚠️ Warning
___
**Environment variables are hardcoded in [`docker-compose.yaml`](./docker-compose.yaml).**  
This is only for testing and demonstration.  
Do not use this setup in production.

## ⚡️ Getting started
___
### 1. Clone the repository

To clone the repository, open a terminal and run the following commands:
```bash 
git clone https://github.com/BlagoTcherecharov/Url_shortener.git
cd Url_shortener
```

### 2. Start the application with Docker

> **Note:**  
> On Windows, make sure Docker Desktop is installed and running before using any `docker compose` commands.  

To start the application with Docker, run the following command:
```bash 
docker compose up -d
```

## 🚀 Testing the Application
___
If you’ve reached this step without any issues, it means all containers are running correctly.

Now to test the app, open the interactive API documentation:

**http://localhost:8000/docs**

Inside Swagger UI, expand an endpoint, click Try it out, fill in the required fields, and press Execute.

### Creating a shortened URL (POST /shorten)

When creating a shortened URL, you need to send a JSON body like this:
```bash
{
  "original_url": "https://github.com/",
  "expires_after": 1
}
```

- **original_url** — the URL you want to shorten
- **expires_after** — duration in days before the link expires (value must be above 0)

If the request is valid, the API will return a JSON object containing the generated short code, the full shortened URL, and the expiration date:
```bash
{
  "slug": "JTBmUJ6",
  "short_url": "http://localhost:8000/JTBmUJ6",
  "expires_at": "2026-03-31T17:05:08.103136"
}
```

This response contains:

- **slug** — the unique short code generated for your URL
- **short_url** — the full shortened URL
- **expires_at** — the exact date and time when the link will expire

>👆 Tip: Copy the value of the slug, you will need it to test the GET /{slug} endpoint.

### Retrieving the Original URL (GET /{slug})

To retrieve the original URL, use the slug you received from the POST request.
In Swagger UI, the endpoint accepts the slug as a path parameter.

When testing the endpoint, provide the slug like this:
```bash
JTBmUJ6
```

If the slug is valid and the link has not expired, the API will return the original URL:
```bash
{
  "original_url": "https://github.com/"
}
```
This response contains:

- **original_url** — the URL associated with the provided slug

> 🔔 Note: The GET request may return an error if the slug is invalid (**404 Not Found**) or if the link has expired (**410 Gone**).

## 🛑 Stopping the Application
___
To stop the application, return to the terminal where you started Docker and run one of the commands below.

### Stopping the app with deleting volumes (recommended for testing)
If you were only testing the application, this is the preferred option.
It shuts down the containers and removes all volumes, ensuring no test data remains.

```bash
docker compose down -v
```

### Stopping the app without deleting volumes
Use this if you want to keep your PostgreSQL and Redis data for future runs.

```bash
docker compose down
```
Your data will still be available the next time you start the app.


