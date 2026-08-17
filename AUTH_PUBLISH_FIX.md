# Authentication + Real Quiz Creator Fix

## Fixed
- JWT `sub` is now encoded as a string, so PyJWT validates sessions correctly.
- `/api/quizzes` now requires a valid authenticated account. It never falls back to the first database user or a guest creator.
- Every published quiz gets `author_id`, `author_username`, `author_avatar`, and `author_school_name` from the authenticated account on the server.
- Sign-up now supports email + password + username + school + avatar.
- Login supports username + password and keeps legacy password-less accounts working until they set a password.
- Expired/invalid sessions are rejected instead of silently publishing under another user.
- The UI checks for an active token before publishing and asks the user to sign in again when needed.

## Build on Windows
From the `frontend` directory:

```powershell
npm install
npm run build
```

Then start the project normally with `run_app.py`.

The production `dist` folder in this archive is the previous build because this Linux environment cannot run the native Windows Rollup package included in the original project. Rebuilding on Windows regenerates it from the corrected source.
