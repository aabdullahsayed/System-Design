# 2. Containers

## Run a web server
```bash
docker run -d --name web -p 8080:80 nginx:alpine
```
`-d` runs in the background. `-p 8080:80` maps host port 8080 to container port 80.

Open http://localhost:8080.

## Inspect it
```bash
docker ps
docker logs web
docker exec -it web sh
```
Inside the container:
```sh
cat /etc/os-release
echo "<h1>Changed inside</h1>" > /usr/share/nginx/html/index.html
exit
```
Refresh the browser.

## Lifecycle
```bash
docker stop web
docker ps -a
docker start web
docker rm -f web
```
Run the `docker run` command again. Your edit is gone, because changes live in the container that you removed.

```bash
docker rm -f web
```

## Challenge
Run two nginx containers at the same time, on ports 8081 and 8082.

<details><summary>Solution</summary>

```bash
docker run -d --name web1 -p 8081:80 nginx:alpine
docker run -d --name web2 -p 8082:80 nginx:alpine
docker rm -f web1 web2
```
</details>

Next: [Images](03-images.md)
