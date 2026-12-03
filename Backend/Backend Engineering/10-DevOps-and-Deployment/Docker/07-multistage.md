# 7. Multi-stage builds

Build with a large toolchain, ship only the result. Files are in `labs/07-multistage`.

```bash
cd labs/07-multistage
docker build -f Dockerfile.single -t go-single .
docker build -t go-multi .
docker images
```
Compare the sizes of `go-single` and `go-multi`.

```bash
docker run --rm go-multi
cd ../..
```

## Good habits
- Pin image tags; avoid relying on `latest`.
- Add a `.dockerignore`.
- Copy dependency files before source code.
- Run as a non-root user.
- Never put secrets in a Dockerfile or image.

Next: [Troubleshooting](08-troubleshooting.md)
