<!--
When to use: for every project — create it at setup, and update it whenever the setup, commands, or stack change.
When not to use: never skip it; a project without a README is a project nobody else can run. If the project is private and tiny, a short version is fine, but keep the setup and test commands.
-->

# <Project name>

<One or two sentences: what this project is, and who it is for.>

## Stack

- Frontend: <e.g. Next.js>
- Backend: <e.g. Node>
- Database: <e.g. PostgreSQL>
- Package manager: <e.g. pnpm / npm>

## Setup

```bash
# TODO: the exact commands, in order — install, copy the example env file, run migrations.
<install command>
cp .env.example .env
<database setup / migration command>
```

## Run it

```bash
# TODO: how to start the app in development, and where it listens.
<dev command>
# App runs at http://localhost:<port>
```

## Commands

| Command | What it does |
| ------- | ------------ |
| `<test command>` | Run the test suite |
| `<lint command>` | Check code style and types |
| `<build command>` | Build for production |

## Tests

```bash
# TODO: the command that runs the full suite, and any command that runs one module's tests.
<test command>
```

## Project layout

```
<TODO: the top-level folders, one line each — what lives where, so a new developer can find things.>
```

## Contributing

<How changes land: branch, build, test, review — and where the studio's rules live.>

## License

<e.g. MIT>
