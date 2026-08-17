# Password-Free Account System

The authentication system now uses only:
- Username
- School name
- Student ID
- Avatar (registration)

Passwords have been removed from registration/login requests and the authentication UI. The backend no longer verifies or creates passwords. Existing legacy password hashes may remain in the SQLite schema for backward compatibility, but they are ignored by the authentication routes.

Quiz publishing still requires a valid login token. The token is created after the username + Student ID + school match is verified, and the quiz is linked to the authenticated account.

Rebuild frontend on Windows:

```powershell
cd "quiz web island\\frontend"
npm install
npm run build
```
