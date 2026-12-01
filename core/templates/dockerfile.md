<!--
When to use: for one service that ships as a container — copy it, fill in the placeholders, and prove the image builds from a clean checkout.
When not to use: for a service that ships as a plain process on a machine; for a multi-service stack, use the docker-compose template alongside this one.
-->

# Dockerfile — <service>

## Image

```dockerfile
# Pinned base image — the pin is reviewed on purpose, never floated.
FROM node:<version>-alpine

# The service runs as a non-root user. Never run as root in a container.
RUN addgroup -S app && adduser -S app -G app
WORKDIR /app

# Install first, so the layer is cached until the dependencies change.
COPY package.json package-lock.json ./
RUN npm ci --omit=dev

# Copy the app in. The ignore file keeps secrets, local environment
# files, and build caches out of the image.
COPY . .
RUN npm run build

USER app
EXPOSE <port>

# The health endpoint the container must answer.
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD node -e "fetch('http://127.0.0.1:<port>/health').then(r => { if (!r.ok) process.exit(1) })"

CMD ["node", "dist/index.js"]
```

## Ignore file (.dockerignore)

```text
node_modules
.git
.env
.env.*
*.log
dist
coverage
```

## Record

- **Image:** `<registry>/<service>:<version>`
- **Base image:** `node:<version>-alpine`
- **Build proven:** <date, from a clean checkout>
- **Health proven:** <date, container answered /health>

