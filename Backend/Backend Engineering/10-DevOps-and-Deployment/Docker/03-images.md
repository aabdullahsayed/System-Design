# 3. Build your own image

Files are in `labs/03-python-app`.

```bash
cd labs/03-python-app
```

## Read the Dockerfile
| Line | Purpose |
|------|---------|
| `FROM` | Base image |
| `WORKDIR` | Working directory inside the image |
| `COPY requirements.txt` then `RUN pip install` | Cached until dependencies change |
| `COPY app.py` | Your code |
| `USER` | Do not run as root |
| `CMD` | Default start command |

## Build and run
```bash
docker build -t hello-py:1.0 .
docker run -d --name hello -p 5000:5000 hello-py:1.0
```
Open http://localhost:5000. On macOS, if port 5000 is taken (AirPlay), use `-p 5001:5000`.

## See the cache work
Change the message in `app.py`, then:
```bash
docker build -t hello-py:1.1 .
```
The `pip install` step shows `CACHED`.

## Environment variables
```bash
docker rm -f hello
docker run -d --name hello -p 5000:5000 -e GREETING="Salam" hello-py:1.1
```

## Explore and clean up
```bash
docker images
docker history hello-py:1.1
docker rm -f hello
cd ../..
```

## Challenge
Add a `/health` route that returns `ok`, build it as `1.2`, and test it.

<details><summary>Solution</summary>

Add to `app.py`:
```python
@app.get("/health")
def health():
    return "ok"
```
Then, from `labs/03-python-app`, run `docker build -t hello-py:1.2 .`, start it with `docker run --rm -p 5000:5000 hello-py:1.2`, and visit `/health`.
</details>

Next: [Volumes](04-volumes.md)
