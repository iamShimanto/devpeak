---
name: oauth-integrate
description: Integrate one OAuth provider — login, scopes, token storage, and refresh — so users sign in safely and tokens never leak; use it when a product adds sign-in with a third party.
invoked-by: model
cost: high
---

## Purpose

OAuth looks like a button — "Sign in with X" — and the failures
are silent and total: a token stored where JavaScript can read
it, a scope that asks for more than the product needs, a refresh
that never happens and a user locked out. This skill integrates
the provider so the login is safe, the scopes are minimal, and
the tokens live where only the server can reach them.

It integrates one provider for one product. It never puts a token
in local storage, never asks for a scope the product does not
use, and never trusts an identity it did not verify.

## Inputs

- The provider: its authorization and token endpoints, its
  scopes, and its userinfo.
- The login flow: what the product needs to know about the user,
  and nothing more.
- The token rules: where tokens live, how they refresh, and how
  they are revoked.

## Steps

1. Read the provider's official docs — version-checked — for the
   authorization code flow with PKCE, and record the citations.
   The implicit flow is not used; the code flow with PKCE is the
   safe one.
2. Ask for the smallest scopes the product needs, and say why
   each one is needed. A scope asked for "just in case" is data
   taken without a reason.
3. Verify the state and the code on the callback, verify the ID
   token's signature and audience, and reject anything that does
   not check out.
4. Store the tokens server-side, in the session, with rotation
   and expiry. A token in local storage is a token any script
   on the page can steal.
5. Wire the refresh and the revoke: the token refreshes before
   it dies, and disconnecting revokes it at the provider, not
   just in the product.

## Outputs

- The OAuth integration: login, scopes, tokens, refresh, revoke.
- The test evidence: a bad state rejected, a bad token rejected,
  a refresh proved, a revoke proved.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "Local storage is simpler." | Simpler and stealable. A token any script can read is a token already leaked. |
| "We might need that scope later." | Later is when you ask for it, with a reason. Now is when you take data you do not need. |
| "State is just a random string." | State is the check that the login returning is the login you started. Without it, the login is forgeable. |
| "The provider handles security." | The provider handles its side. Your side — the state, the verification, the storage — is yours. |

## Red flags

- A token in local storage or a cookie JavaScript can read.
- The implicit flow in use.
- A scope asked for without a named need.
- A callback that does not verify state, or an ID token whose
  signature and audience were never checked.
- A disconnect that does not revoke at the provider.

## Golden run

- **Input:** the loans service adds sign-in with a provider:
  profile and email scopes only, code flow with PKCE.
- **Expected output:** login works, tokens live server-side,
  a bad state is rejected, a forged ID token is rejected, refresh
  works, and disconnect revokes at the provider.
- **Pass criteria:** minimal scopes; state and token verified;
  tokens never in the client; refresh and revoke proved.
- **Cost:** high — one provider, full flow, five proofs.
- **Context:** ~946 tokens to load the full skill; ~44 tokens descriptions-first.

## Done means

- [ ] Code flow with PKCE; no implicit flow.
- [ ] Scopes are minimal, each with a named need.
- [ ] State and ID token are verified on the callback.
- [ ] Tokens live server-side, never in the client.
- [ ] Refresh and revoke are proved.
