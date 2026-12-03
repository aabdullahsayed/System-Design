# 6. Docker Compose

Compose describes several containers in one file. Files are in `labs/06-compose`.

```bash
cd labs/06-compose
docker compose up -d --build
docker compose ps
```
Open http://localhost:8000 and refresh. The counter goes up.

## What to notice in compose.yaml
- `web` connects to Redis using the hostname `redis`.
- `healthcheck` plus `depends_on` makes `web` wait until Redis is ready.
- The `redisdata` volume keeps the count.

## Everyday commands
```bash
docker compose logs web
docker compose exec redis redis-cli get hits
docker compose down             # keeps volumes
docker compose up -d            # count is preserved
```

## Challenge
Publish the app on port 9000 instead.

<details><summary>Solution</summary>

Change the ports entry to `"9000:8000"`, then run `docker compose up -d`.
</details>

## Clean up
```bash
docker compose down -v          # deletes volumes too
cd ../..
```

Next: [Multi-stage builds](07-multistage.md)
