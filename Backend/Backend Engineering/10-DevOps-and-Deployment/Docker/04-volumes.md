# 4. Volumes and bind mounts

## Named volume: data that survives
```bash
docker volume create pgdata
docker run -d --name db -e POSTGRES_PASSWORD=devpass -v pgdata:/var/lib/postgresql/data postgres:17-alpine
```
Wait a few seconds until this reports "accepting connections":
```bash
docker exec db pg_isready -h 127.0.0.1
```
Create data:
```bash
docker exec db psql -U postgres -c "CREATE TABLE notes(t text); INSERT INTO notes VALUES ('still here');"
```
Destroy the container and make a new one:
```bash
docker rm -f db
docker run -d --name db -e POSTGRES_PASSWORD=devpass -v pgdata:/var/lib/postgresql/data postgres:17-alpine
docker exec db pg_isready -h 127.0.0.1
```
When it is ready:
```bash
docker exec db psql -U postgres -c "SELECT * FROM notes;"
```

## Bind mount: live editing
From the `docker-tutorial` folder:
```bash
docker run -d --name site -p 8080:80 -v "${PWD}/labs/04-site:/usr/share/nginx/html:ro" nginx:alpine
```
Open http://localhost:8080, edit `labs/04-site/index.html`, and refresh.

## Clean up
```bash
docker rm -f db site
docker volume rm pgdata
```

## Challenge
What happens to a named volume when you run `docker rm -f` on its container?

<details><summary>Solution</summary>
It stays. Remove it explicitly with `docker volume rm`.
</details>

Next: [Networking](05-networking.md)
