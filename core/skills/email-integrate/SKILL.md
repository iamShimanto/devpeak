---
name: email-integrate
description: Integrate one email provider — sending, templates, and bounces — so mail reaches the inbox and failures are visible; use it when a product sends its first email or its mail stops arriving.
invoked-by: model
cost: medium
---

## Purpose

Email fails quietly: the message that lands in spam, the
template with the wrong name, the bounce nobody reads, the
provider that silently drops what it cannot send. This skill
integrates the provider so mail is sent through verified
templates, bounces and complaints are handled, and every failure
is visible — because an email nobody sees is a user never told.

It integrates one provider for one product. It never sends from
an unverified domain, never puts personal data in a log, and
never treats "sent" as "delivered".

## Inputs

- The provider: its sending API, its templates, and its bounce
  and complaint events.
- The mail the product sends: welcome, reset, receipt, and alert
  — each with its template and its trigger.
- The domain: its SPF, DKIM, and DMARC records.

## Steps

1. Read the provider's official docs — version-checked — for
   sending, templates, and events, and record the citations.
2. Verify the sending domain first: SPF, DKIM, and DMARC in
   place, before the first mail. Mail from an unverified domain
   is mail that lands in spam.
3. Move every message into a template with named variables, and
   prove each template renders with real data. A template with
   a missing variable is a mail with a hole in it.
4. Wire the events: bounces and complaints mark the address and
   stop further mail to it. Mailing a bouncing address is noise
   that hurts the domain's reputation.
5. Log the send, the delivery, and the failure — never the body,
   never personal data — and alert when the failure rate rises.

## Outputs

- The email integration: templates, sending, events, logging.
- The domain verification proof.
- The bounce and complaint handling.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Sent means delivered." | Sent means the provider accepted it. Delivered is an event, and the event is what is watched. |
| "The template looks fine." | Looks fine is not rendered. A template proved with real data is a template that works. |
| "Bounces are rare." | Rare bounces unhandled become a reputation problem, and a reputation problem becomes every mail in spam. |
| "SPF and DKIM are ops work." | They are part of the integration. Without them, the mail is sent and never seen. |

## Red flags

- Mail sent from an unverified domain.
- A template never rendered with real data.
- A bounce that changes nothing.
- A log line carrying a mail body or personal data.
- A failure rate nobody watches.

## Golden run

- **Input:** the loans service sends welcome, password reset,
  and receipt mail; the domain is unverified and bounces are
  ignored.
- **Expected output:** the domain is verified, the three
  templates render with real data, bounces stop further mail,
  and failures are logged and watched.
- **Pass criteria:** SPF/DKIM/DMARC in place; templates proved;
  bounces handled; no personal data in logs.
- **Cost:** medium — one provider, three templates, one domain.
- **Context:** ~899 tokens to load the full skill; ~47 tokens descriptions-first.

## Done means

- [ ] The sending domain is verified before the first mail.
- [ ] Every template was rendered with real data.
- [ ] Bounces and complaints stop further mail to that address.
- [ ] Sends, deliveries, and failures are logged without personal data.
- [ ] A rising failure rate alerts someone.
