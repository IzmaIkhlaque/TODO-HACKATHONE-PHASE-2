# ObsidianList

**Premium Dark Task Manager with AI-Powered Natural Language Input**

A beautiful, full-stack task management application featuring a stunning obsidian dark theme, AI-powered task creation using GPT-4, and secure JWT authentication.

---

## Features

- **AI-Powered Task Creation** - Just type naturally like "Buy groceries tomorrow, high priority" and GPT-4 extracts title, priority, tags automatically
- **Beautiful Dark UI** - Premium obsidian theme with violet accents, smooth animations
- **Priority Management** - Color-coded priorities (Low/Medium/High) with visual indicators
- **Smart Tagging** - Organize tasks with custom tags, filter instantly
- **Secure Authentication** - JWT-based auth with httpOnly cookies
- **User Isolation** - Each user's data is completely private and secure
- **Real-time Stats** - Track pending, completed, and high-priority tasks
- **Responsive Design** - Works beautifully on desktop and mobile

---

## Tech Stack

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **React Hooks** - Custom hooks for state management

### Backend
- **FastAPI** - High-performance Python API framework
- **SQLModel** - SQL databases with Python types
- **PostgreSQL** - Neon serverless database
- **JWT Authentication** - Secure token-based auth
- **OpenAI GPT-4** - AI-powered task parsing

---

## Screenshots

### Landing Page
Beautiful dark landing page with gradient text and cyberpunk aesthetics.

### Dashboard
Clean task management interface with stats, filters, and AI chat input.

---

## Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- PostgreSQL database (Neon recommended)
- OpenAI API key

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/obsidianlist.git
cd obsidianlist
```

### 2. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

Create `backend/.env`:
```env
DATABASE_URL=postgresql://user:password@host/database?sslmode=require
BETTER_AUTH_SECRET=your-secret-key-minimum-32-characters
OPENAI_API_KEY=sk-your-openai-api-key
CORS_ORIGINS=http://localhost:3000
```

Run migrations and start server:
```bash
alembic upgrade head
uvicorn app.main:app --reload --port 8000
```

### 3. Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install
```

Create `frontend/.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Start development server:
```bash
npm run dev
```

### 4. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## Deployment

### Database (Neon - Free)

1. Create account at [neon.tech](https://neon.tech)
2. Create new project
3. Copy connection string

### Backend (Render - Free)

1. Create account at [render.com](https://render.com)
2. New Web Service → Connect GitHub repo
3. Configure:
   - **Root Directory**: `backend`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Add environment variables (DATABASE_URL, BETTER_AUTH_SECRET, OPENAI_API_KEY, CORS_ORIGINS)

### Frontend (Vercel - Free)

1. Create account at [vercel.com](https://vercel.com)
2. Import GitHub repository
3. Configure:
   - **Framework**: Next.js
   - **Root Directory**: `frontend`
4. Add environment variable: `NEXT_PUBLIC_API_URL=https://your-backend.onrender.com`

---

## API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/signup` | Create new account |
| POST | `/auth/login` | Login and get JWT |
| POST | `/auth/logout` | Clear JWT cookie |
| GET | `/auth/me` | Get current user |

### Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks` | List all user's tasks |
| POST | `/api/tasks` | Create new task |
| GET | `/api/tasks/{id}` | Get single task |
| PUT | `/api/tasks/{id}` | Update task |
| DELETE | `/api/tasks/{id}` | Delete task |
| PATCH | `/api/tasks/{id}/complete` | Toggle completion |

### AI Assistant
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/ai-assist` | Create task from natural language |

---

## Project Structure

```
obsidianlist/
├── backend/
│   ├── app/
│   │   ├── config/          # Database configuration
│   │   ├── models/          # SQLModel models (User, Task)
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── routers/         # API routes (auth, tasks, ai)
│   │   ├── services/        # Business logic
│   │   ├── dependencies/    # FastAPI dependencies
│   │   └── main.py          # FastAPI application
│   ├── alembic/             # Database migrations
│   ├── requirements.txt     # Python dependencies
│   └── .env                 # Environment variables
│
├── frontend/
│   ├── app/                 # Next.js App Router pages
│   │   ├── page.tsx         # Landing page
│   │   ├── login/           # Login page
│   │   ├── signup/          # Signup page
│   │   └── dashboard/       # Main dashboard
│   ├── components/
│   │   ├── landing/         # Landing page components
│   │   └── dashboard/       # Dashboard components
│   ├── hooks/               # Custom React hooks
│   ├── lib/                 # API client utilities
│   └── .env.local           # Environment variables
│
└── README.md
```

---

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://...      # Neon connection string
BETTER_AUTH_SECRET=...             # JWT secret (32+ chars)
OPENAI_API_KEY=sk-...              # OpenAI API key
CORS_ORIGINS=http://localhost:3000 # Allowed origins
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000  # Backend URL
```

---

## Security Features

- **JWT Authentication** - Secure token-based authentication
- **httpOnly Cookies** - Tokens stored in secure cookies
- **Password Hashing** - bcrypt with salt
- **User Isolation** - Users can only access their own data
- **CORS Protection** - Configurable allowed origins
- **Security Headers** - X-Content-Type-Options, X-Frame-Options, HSTS
- **Rate Limiting** - 10 requests/minute on AI endpoint

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## License

This project is part of the Governor Sindh IT Initiative - Q4 Hackathon.

---

## Acknowledgments

- Built with [Next.js](https://nextjs.org/)
- API powered by [FastAPI](https://fastapi.tiangolo.com/)
- AI by [OpenAI](https://openai.com/)
- Database by [Neon](https://neon.tech/)
- Deployed on [Vercel](https://vercel.com/) & [Render](https://render.com/)

---

**Made with obsidian darkness and violet dreams**
