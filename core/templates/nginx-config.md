<!--
When to use: when a service sits behind a reverse proxy — copy it, fill in the names and ports, and prove the proxy passes health and traffic.
When not to use: for a service reached directly with no proxy in front; for TLS certificates, follow the platform's own certificate flow, not this template.
-->

# Nginx — <service>

```nginx
# Upstream: the service the proxy passes traffic to.
upstream <service> {
    server 127.0.0.1:<port>;
    keepalive 32;
}

server {
    listen 80;
    server_name <domain>;

    # Health endpoint first: cheap, exact, and never cached.
    location = /health {
        proxy_pass http://<service>;
        proxy_http_version 1.1;
        access_log off;
    }

    location / {
        proxy_pass http://<service>;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        # Timeouts that fail fast instead of hanging the user.
        proxy_connect_timeout 5s;
        proxy_read_timeout 30s;
    }

    # Static assets, where the service serves any: cached, versioned.
    location /static/ {
        proxy_pass http://<service>;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

## Checks before reload

- `nginx -t` passes — the config is valid before it is live.
- `/health` answers through the proxy with the deployed version.
- The main pages load through the proxy, and login works.

## Record

- **Domain:** <domain>
- **Upstream:** 127.0.0.1:<port>
- **Reloaded:** <date, with the health result after reload>

