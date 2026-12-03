# 8. Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| `port is already allocated` | Port in use | Use another host port, or stop the other process |
| `name is already in use` | Old container exists | `docker rm -f NAME` |
| Container exits immediately | Main process ended or crashed | `docker logs NAME` |
| `Cannot connect to the Docker daemon` | Docker not running | Start Docker Desktop or the service |
| `permission denied` on Linux | User not in `docker` group | See lesson 1 |
| App unreachable from browser | App listens on 127.0.0.1, or no `-p` | Listen on 0.0.0.0 and publish the port |

## Debug exercise
```bash
docker run -d --name broken postgres:17-alpine
docker ps -a
docker logs broken
```
Why did it stop? Fix it.

<details><summary>Solution</summary>

No password was set.
```bash
docker rm -f broken
docker run -d --name broken -e POSTGRES_PASSWORD=devpass postgres:17-alpine
docker rm -f -v broken
```
</details>
