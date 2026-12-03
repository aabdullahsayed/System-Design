# Docker cheat sheet

| Task | Command |
|------|---------|
| Run in background | `docker run -d --name N -p H:C IMAGE` |
| List containers | `docker ps -a` |
| Logs | `docker logs -f N` |
| Shell inside | `docker exec -it N sh` |
| Stop / remove | `docker stop N` / `docker rm N` |
| Build | `docker build -t NAME:TAG .` |
| List images | `docker images` |
| Remove image | `docker rmi NAME:TAG` |
| Volumes | `docker volume ls` |
| Networks | `docker network ls` |
| Compose up / down | `docker compose up -d` / `docker compose down` |
| Disk usage | `docker system df` |
| Remove unused data (careful) | `docker system prune` |
