# Free deployment setup

This project is split into:

- `frontend`: React app
- `app.py`: FastAPI backend

## Recommended free setup

- Frontend: Vercel or Netlify
- Backend: Render free web service

## Important limitation

Most free backend hosts do not stay awake 24/7. On free plans, the backend may sleep after inactivity and take a few seconds to wake up on the next request.

## Backend on Render

1. Push this project to GitHub.
2. Create a new Render Web Service from the repo.
3. Render will use `render.yaml`.
4. After the frontend is deployed, set the `FRONTEND_URL` environment variable in Render to your frontend URL.

Example:

```text
FRONTEND_URL=https://your-frontend.vercel.app
```

## Frontend on Vercel

1. Import the `frontend` folder as a Vercel project.
2. Add this environment variable in Vercel:

```text
REACT_APP_API_BASE_URL=https://your-render-service.onrender.com
```

3. Build command:

```text
npm run build
```

4. Output directory:

```text
build
```

## Local development

- Backend: `uvicorn app:app --reload`
- Frontend: `npm start`

For local frontend development, the existing CRA proxy still works.
