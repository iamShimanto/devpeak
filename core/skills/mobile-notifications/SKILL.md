---
name: mobile-notifications
description: Handle the notifications that live inside the app — local reminders, badges, grouping, and quiet hours — so the app speaks once, clearly, and then stops; use it when the app reminds the user itself.
invoked-by: both
cost: low
---

## Purpose

Not every reminder needs a server. Mobile-notifications covers the ones the phone schedules itself — a local reminder, a badge count, a grouped inbox — and the rules that keep them from becoming noise: quiet hours, one reminder per thing, and a badge that means something.

This is not push-setup. Push arrives from the server when the app is closed; these notifications are scheduled by the app itself, on the device. The two skills name each other so they are never confused, and a reminder is never sent by both.

## Inputs

- The reminders the app schedules itself, and when each one fires.
- The badge rule: what the count means, and when it clears.
- The quiet hours, and who sets them.
- The grouping: which notifications belong together in one thread.

## Steps

1. List the local reminders from the mobile-push-notification template's local section: trigger, text, and the screen each one opens.
2. Schedule each reminder once, with an id the app can cancel; a reminder that cannot be cancelled is a reminder that fires after the user fixed the thing.
3. Set the badge rule: the count is the number of unread things, and opening the thing clears its count — never the whole badge at once.
4. Group by subject, so five reminders about one loan arrive as one thread, not five.
5. Respect quiet hours: nothing fires inside them except what the user explicitly marked urgent.
6. Prove it: schedule, fire, tap, and watch the badge clear; cancel one and watch it never fire.

## Outputs

- Local reminders scheduled once each, cancellable by id.
- A badge rule the user can read: count means unread things.
- Grouped threads, quiet hours respected.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "A reminder that cannot be cancelled is fine, it is only one." | A reminder that fires after the user fixed the thing is a reminder that teaches the user to ignore all of them. |
| "Badges can just count everything." | A badge that counts everything means nothing; the count is unread things, and it clears when the thing is read. |
| "Quiet hours are a nice-to-have." | A notification at 3 a.m. is an uninstall; quiet hours are the feature, not the polish. |

## Red flags

- A reminder with no id, so it cannot be cancelled.
- A badge that counts everything, or never clears.
- Five notifications where one grouped thread belongs.
- A notification fired inside quiet hours that was not marked urgent.
- The same reminder sent by both push and local scheduling.

## Golden run

- **Input:** A loans app: a local reminder to finish a draft application, a badge counting unread decisions, and quiet hours from 22:00 to 07:00.
- **Expected output:** The reminder fires once and opens the draft; the badge counts unread decisions and clears on read; nothing fires in quiet hours.
- **Pass criteria:** The reminder opens the right screen, the badge clears correctly, and a cancelled reminder never fires.
- **Cost:** low — reminders, badge rule, grouping, quiet hours, and a device proof.
- **Context:** ~939 tokens to load the full skill; ~49 tokens descriptions-first.

## Done means

- [ ] Every local reminder has an id and can be cancelled.
- [ ] The badge counts unread things and clears on read.
- [ ] Notifications about one subject arrive grouped.
- [ ] Quiet hours are respected except for user-marked urgent items.
- [ ] No reminder is sent by both push and local scheduling.
- [ ] The proof ran on a device or emulator: schedule, fire, tap, cancel.
