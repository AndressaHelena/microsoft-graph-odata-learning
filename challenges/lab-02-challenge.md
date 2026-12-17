# Lab 02 Challenge: Query Detective

> **Companion lab:** [Lab 02](../labs/02-odata-queries.md) · **Level:** Beginner · **Submission:** Pull Request

## Mission

Apply the concepts from the lab independently. Use your own safe test environment and explain what you observe, not just which requests you ran.

## Tasks

### 1. Select only what matters

Run `GET /me?$select=id,displayName,mail` and explain why `$select` is useful.

### 2. Filter a collection

Run a supported `/users` query with `$filter=startswith(displayName,'M')`; choose a different initial if needed.

### 3. Compare results

Explain how the response changes between a basic query and a query with `$select` or `$filter`.

## Submission checklist

- [ ] I completed the tasks and explained the results in my own words.
- [ ] I included only sanitized screenshots.
- [ ] I did not include tokens, credentials, real user identifiers, email addresses, or sensitive organizational data.
- [ ] I checked that all screenshots correspond to the requests described.

## Suggested evidence

| File | Evidence |
|---|---|
| `01-select.png` | Screenshot for evidence step 1; redact sensitive data. |
| `02-filter.png` | Screenshot for evidence step 2; redact sensitive data. |

## How to submit

1. Fork the repository and complete [Lab 02](../labs/02-odata-queries.md).
2. Create `submissions/<your-github-username>/lab-02/`.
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
