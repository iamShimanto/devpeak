---
name: docker-setup
description: Write the container definition for one service — image, build, and compose file — and prove the image builds and the service answers health inside it; use it when a service needs to ship as a container.
invoked-by: both
cost: medium
---

## Purpose

A service that only runs on one machine is a service waiting to break on the next one. Docker-setup turns a service into a container that builds the same way everywhere: the image definition names the exact runtime, the exact install steps, and the exact files the service needs, and nothing it does not. A container that builds on the developer's laptop and fails in CI is not a container definition — it is a guess, and this skill removes the guess.

The image is also a security boundary. Secrets are never baked into an image, the base image is pinned to a version, and the container runs as a non-root user with only the ports and volumes the service needs. An image that carries a credential or runs as root is a deploy that hands the keys to anyone who pulls it.

## Inputs

- The service: its runtime, its version, and how it starts.
- The files the image needs — and the files it must leave out (secrets, local config, build caches).
- The health endpoint the container must answer, and the port it listens on.
- The compose file the service needs, if it runs with a database, a queue, or another service.

## Steps

1. Read the service's start command, its runtime version, and its dependencies from the project — never guess a version that the lockfile already states.
2. Write the image definition from the Dockerfile template in core/templates/dockerfile.md: pinned base image, one install step, the app copied in, a non-root user, the health endpoint exposed.
3. Write the ignore file so secrets, local environment files, and build caches never enter the image. Check it by listing what the build context actually contains.
4. Write the compose file from the docker-compose template when the service needs a database or a queue: named volumes for data, health conditions on dependencies, no secret in the file — environment values come from the environment.
5. Build the image from a clean checkout and watch it build end to end. A build that only works with a warm cache is a build that will fail on the deploy machine.
6. Run the container and call its health endpoint until it answers. A container that starts but never answers health is not running — it is waiting to be noticed.
7. Record the image name and tag, the build time, and the health result in the release checklist, so the deploy step can use exactly this image and no other.

## Outputs

- An image definition and a compose file, both filled in from the templates.
- A built image with a name and a tag, proven to build from a clean checkout.
- A running container that answers its health endpoint.
- A note in the release checklist naming the exact image to deploy.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "The image builds on my machine, that is enough." | A build that depends on the local machine's cache or files fails on the deploy machine; the proof is a clean-checkout build. |
| "The base image can float to latest, it is always better." | A floating base image changes under the deploy without anyone noticing; the base is pinned and the pin is reviewed on purpose. |
| "One secret in the image is fine, nobody pulls it." | An image is copied, cached, and shared; a secret baked in is a secret given away. Secrets arrive through the environment, never the image. |
| "Health can wait — the container started, so it works." | A started container that never answers health is a dead service the deployer cannot see; health is part of the definition, not an afterthought. |

## Red flags

- The base image is unpinned, or the image carries a secret or a local environment file.
- The container runs as root, or exposes a port the service does not need.
- The build passes only with a warm cache, or fails from a clean checkout.
- The container starts but never answers its health endpoint.
- The compose file holds a secret in plain text instead of reading it from the environment.

## Golden run

- **Input:** a Node service with a /health endpoint, a pinned Node version in its lockfile, and a Postgres database it needs at runtime.
- **Expected output:** an image definition with the pinned base, a non-root user, and the health endpoint; a compose file with a named volume for Postgres and a health condition on the database; an image built from a clean checkout; the container answering /health.
- **Pass criteria:** the image builds clean, the container answers health, no secret or local environment file is in the image, and the release checklist names the exact image tag.
- **Cost:** medium — image definition, compose file, clean build, health proof.
- **Context:** ~1390 tokens to load the full skill; ~50 tokens descriptions-first.

## Done means

- [ ] The base image is pinned to a version, and the pin is stated.
- [ ] The image builds from a clean checkout, not only with a warm cache.
- [ ] No secret, local environment file, or build cache is in the image.
- [ ] The container runs as a non-root user with only the ports it needs.
- [ ] The container answers its health endpoint.
- [ ] The compose file, where one exists, uses named volumes and health conditions, and holds no secret.
- [ ] The image name and tag are recorded in the release checklist.
- [ ] The definition came from the Dockerfile template, and any change to the template is named.
