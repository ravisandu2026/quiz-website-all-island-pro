# User Identity Card Update

Implemented:
- Quiz cards now display the real quiz creator username.
- Quiz cards now display the creator's school name.
- Creator avatar is displayed on the card.
- Creator identity is shown in the card's cover area for a more realistic modern UI.
- Fixed the existing `author_usernames` frontend typo; it now uses `author_username`.
- Backend quiz summary/detail responses now include `author_avatar` and `author_school_name`.
- Newly created quizzes return the creator identity data immediately.

After editing the frontend, rebuild it with:

```bash
cd frontend
npm install
npm run build
```

The generated `frontend/dist` should then be used by the desktop/offline wrapper.
