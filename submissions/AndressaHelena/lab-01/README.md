# Lab 01 Submission

**GitHub username:** @AndressaHelena

## Queries executed - Evidence

1. `GET https://graph.microsoft.com/v1.0/me` — Status: 
<img width="441" height="196" alt="Captura de tela 2026-12-18 170820" src="https://github.com/user-attachments/assets/a8ff3041-859a-4d93-81bf-a78e6ffcef79" />

2. `GET https://graph.microsoft.com/v1.0/me?$select=id,displayName,mail` — Status: 
<img width="413" height="122" alt="Captura de tela 2026-12-18 165431" src="https://github.com/user-attachments/assets/d3c112de-70c9-4767-8813-b1e4d4b7cd69" />

3. `GET https://graph.microsoft.com/v1.0/me?$select=displayName,userPrincipalName` — Status: 
<img width="449" height="153" alt="Captura de tela 2026-12-18 171002" src="https://github.com/user-attachments/assets/30c81ee0-b696-40ea-a129-2908d984fb15" />


## What I learned

I learned that without $select, Microsoft Graph returns the default properties. With $select, I can request only the properties I need, reducing the response size.

## Privacy checklist

- [x] No tokens, secrets, or credentials
- [x] Personal and tenant-specific values are redacted
- [x] Screenshots show the relevant request and HTTP status
