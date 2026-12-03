# 1. Setup

## Install
- **Windows / macOS:** install Docker Desktop from https://docs.docker.com/get-docker/
- **Linux:** install Docker Engine from https://docs.docker.com/engine/install/

On Linux, to run without `sudo` (this grants root-level access to your user), then log out and in:

```bash
sudo usermod -aG docker $USER
```

## Verify
```bash
docker version
docker compose version
docker run hello-world
```
You should see "Hello from Docker!".

## Key ideas
| Term | Meaning |
|------|---------|
| Image | Read-only template (app plus dependencies) |
| Container | A running (or stopped) instance of an image |
| Registry | Where images are stored, such as Docker Hub |
| Dockerfile | Recipe for building an image |

Next: [Containers](02-containers.md)
