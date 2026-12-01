# Logging standards

Logs are how the team sees what the system did when nobody was watching. Good logs are readable, honest, and free of anything that should never leave the machine.

## Levels used correctly

- Use levels as they mean: error for something that failed and needs attention, warn for something wrong that the system handled, info for a notable event, debug for detail nobody needs in production.
- Why: a log level that lies — everything logged as error, or errors logged as info — makes the real failures invisible. The team stops reading, and then a real error hides in plain sight.
- An error log line says what failed, what was being done, and the request id. A line that only says "error" is a placeholder, not a log.

## No secrets or personal data in logs

- Never log a secret, a password, a token, or personal data: no names, emails, addresses, or phone numbers in any log line.
- Why: logs are copied, kept for months, and read by people who should never see that data. A name in a log is a privacy failure that lives in every backup.
- Before logging a request or a payload, strip the sensitive fields. If you are not sure a field is safe, leave it out.

## Readable lines, no spam

- Write log lines a human can read at 3 a.m.: plain words, one event per line, the important facts first.
- Why: logs are read in the middle of an incident, by a tired person. A line that needs decoding is a line that slows the fix.
- No log spam in hot paths. A line logged on every request, every loop iteration, or every cache hit buries the useful lines and costs real money in storage.
- Why: a log that grows faster than anyone can read it is not observability; it is noise the team learns to ignore.
