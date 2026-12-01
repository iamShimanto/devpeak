<!--
When to use: when a service runs with a database, a queue, or another service beside it — copy it, fill in the placeholders, and bring the stack up together.
When not to use: for a single service with no dependencies; for one container alone, the Dockerfile template is enough.
-->

# Compose file — <project>

```yaml
services:
  <service>:
    build: .
    image: <registry>/<service>:<version>
    ports:
      - "<port>:<port>"
    environment:
      # Values come from the environment, never from this file.
      # No secret is written here — see the env-audit skill.
      DATABASE_URL: ${DATABASE_URL}
      NODE_ENV: production
    depends_on:
      db:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "node", "-e", "fetch('http://127.0.0.1:<port>/health').then(r => { if (!r.ok) process.exit(1) })"]
      interval: 30s
      timeout: 5s
      retries: 3
    restart: unless-stopped

  db:
    image: postgres:<version>
    environment:
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      # Named volumes keep the data when the container is replaced.
      - <project>-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5
    restart: unless-stopped

volumes:
  <project>-data:
```

## Record

- **Services:** <service>, db
- **Volumes:** `<project>-data` (named, survives container replacement)
- **Brought up:** <date, with the health result for each service>

