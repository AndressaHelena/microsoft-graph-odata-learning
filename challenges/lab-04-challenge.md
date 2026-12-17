# Lab 04 Challenge: Permission Investigator

> **Companion lab:** [Lab 04](../labs/04-authentication-permissions.md) · **Level:** Beginner · **Submission:** Pull Request

## Mission

Apply the concepts from the lab independently. Use your own safe test environment and explain what you observe, not just which requests you ran.

## Tasks

### 1. Read your profile

Run `GET /me` and inspect **Modify Permissions** for `User.Read`.

### 2. Compare directory access

Run `GET /users?$select=id,displayName` and identify `User.ReadBasic.All`.

### 3. Compare SharePoint access

Run `GET /sites/root` and compare `Sites.Read.All` with `Sites.ReadWrite.All` without granting extra permissions.

### 4. Reason about security

Explain delegated permissions, consent, least privilege, and the difference between 401 and 403.

## Submission checklist

- [ ] I completed the tasks and explained the results in my own words.
- [ ] I included only sanitized screenshots.
- [ ] I did not include tokens, credentials, real user identifiers, email addresses, or sensitive organizational data.
- [ ] I checked that all screenshots correspond to the requests described.

## Suggested evidence

| File | Evidence |
|---|---|
| `01-profile-permissions.png` | Screenshot for evidence step 1; redact sensitive data. |
| `02-users-permissions.png` | Screenshot for evidence step 2; redact sensitive data. |
| `03-sites-permissions.png` | Screenshot for evidence step 3; redact sensitive data. |

## How to submit

1. Fork the repository and complete [Lab 04](../labs/04-authentication-permissions.md).
2. Create `submissions/<your-github-username>/lab-04/`.
3. Add a `README.md` with your queries, observations, and answers.
4. Add the sanitized screenshots from the table above.
5. Open a Pull Request using the lab-submission template.

> **Repository maintainer note:** The existing automated PR validator was initially configured for Lab 01. Extend its rules before requiring automatic checks for this challenge; otherwise new submissions may not be validated as intended.

## Review criteria

- Correct use of the relevant Microsoft Graph endpoints and query options.
- Clear explanation of observed results and any errors.
- Complete, readable, sanitized evidence.
- No unnecessary permission grants or changes to tenant data.

[Back to learning path](../README.md)
