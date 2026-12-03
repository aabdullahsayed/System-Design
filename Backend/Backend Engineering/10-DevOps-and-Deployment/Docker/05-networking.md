# 5. Networking

Containers on the same user-defined network can reach each other by name.

```bash
docker network create labnet
docker run -d --name cache --network labnet redis:7-alpine
docker run --rm --network labnet redis:7-alpine redis-cli -h cache ping
```
Expected: `PONG`.

Now try without the network:
```bash
docker run --rm redis:7-alpine redis-cli -h cache ping
```
It fails because the name `cache` cannot be resolved there.

Note that `cache` has no `-p`: containers reach it, but no port is published to your machine.

```bash
docker network inspect labnet
docker rm -f cache
docker network rm labnet
```

Next: [Compose](06-compose.md)
