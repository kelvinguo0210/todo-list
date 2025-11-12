# Todo List Application

A full-stack 3-tier todo list application built with FastAPI (Python) backend and React (TypeScript) frontend, using SQLite database.

## Architecture

This application follows a clean 3-tier architecture:

1. **Data Layer (Database)**: SQLite database with SQLAlchemy ORM
2. **Business Logic Layer**: Service classes containing business logic
3. **Presentation Layer**: React frontend with TypeScript

### Backend Structure

```
backend/
├── app/
│   ├── models/          # Database models (SQLAlchemy)
│   ├── schemas/         # Pydantic schemas for validation
│   ├── services/        # Business logic layer
│   ├── api/v1/          # API endpoints (FastAPI)
│   ├── config.py        # Application configuration
│   ├── database.py      # Database connection and session management
│   └── main.py          # Application entry point
├── tests/               # Unit and integration tests
├── requirements.txt     # Python dependencies
└── .env.example         # Environment variables template
```

### Frontend Structure

```
frontend/
├── src/
│   ├── components/      # React components
│   ├── services/        # API service layer
│   ├── types/           # TypeScript type definitions
│   ├── hooks/           # Custom React hooks
│   ├── App.tsx          # Main application component
│   └── main.tsx         # Application entry point
├── public/              # Static assets
├── package.json         # Node dependencies
├── tsconfig.json        # TypeScript configuration
└── vite.config.ts       # Vite configuration
```

## Features

- Create, read, update, and delete todos
- Mark todos as completed/active
- Filter todos by status (all, active, completed)
- View statistics (total, completed, pending)
- Responsive UI design
- Input validation and error handling
- RESTful API design
- Clean architecture with separation of concerns

## Prerequisites

- Python 3.8 or higher
- Node.js 18 or higher
- npm or yarn

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file from the example:
   ```bash
   cp .env.example .env
   ```

6. Run the backend server:
   ```bash
   python -m uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`
   - API documentation: `http://localhost:8000/api/v1/docs`
   - Alternative docs: `http://localhost:8000/api/v1/redoc`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env` file from the example:
   ```bash
   cp .env.example .env
   ```

4. Run the development server:
   ```bash
   npm run dev
   ```

   The application will be available at `http://localhost:3000`

## Running Tests

### Backend Tests

```bash
cd backend
pytest
```

For coverage report:
```bash
pytest --cov=app tests/
```

## API Endpoints

### Todos

- `GET /api/v1/todos/` - Get all todos (supports filtering by completion status)
- `GET /api/v1/todos/{id}` - Get a specific todo
- `POST /api/v1/todos/` - Create a new todo
- `PUT /api/v1/todos/{id}` - Update a todo
- `DELETE /api/v1/todos/{id}` - Delete a todo
- `GET /api/v1/todos/stats` - Get todo statistics

### Query Parameters

- `completed`: Filter todos by completion status (true/false)
- `skip`: Number of records to skip (pagination)
- `limit`: Maximum number of records to return (default: 100, max: 1000)

## Best Practices Implemented

### Backend

1. **Separation of Concerns**: Clear separation between models, schemas, services, and API endpoints
2. **Dependency Injection**: Using FastAPI's dependency injection for database sessions
3. **Input Validation**: Pydantic schemas for request validation
4. **Error Handling**: Proper HTTP status codes and error messages
5. **Type Hints**: Full type annotations for better code quality
6. **Documentation**: Comprehensive docstrings and API documentation
7. **Testing**: Unit tests with pytest and test client
8. **Configuration Management**: Environment-based configuration
9. **Database Management**: Proper session handling and connection pooling
10. **CORS Configuration**: Secure CORS setup for frontend communication

### Frontend

1. **TypeScript**: Full type safety across the application
2. **Component Organization**: Reusable and focused components
3. **Custom Hooks**: Encapsulated business logic in custom hooks
4. **Service Layer**: Centralized API communication
5. **Error Handling**: User-friendly error messages
6. **Loading States**: Proper loading and disabled states
7. **Responsive Design**: Mobile-first responsive CSS
8. **Code Organization**: Logical folder structure
9. **Type Definitions**: Shared types for data models
10. **Modern Tooling**: Vite for fast development experience

## Development

### Adding a New Feature

1. **Backend**:
   - Add/modify model in `app/models/`
   - Create/update schema in `app/schemas/`
   - Implement business logic in `app/services/`
   - Add API endpoint in `app/api/v1/`
   - Write tests in `tests/`

2. **Frontend**:
   - Define types in `src/types/`
   - Add API methods in `src/services/`
   - Create components in `src/components/`
   - Update hooks if needed in `src/hooks/`

## Production Deployment

### Backend

1. Set `DEBUG=False` in environment variables
2. Use a production WSGI server (e.g., Gunicorn):
   ```bash
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```
3. Consider using PostgreSQL instead of SQLite
4. Set up proper CORS origins
5. Enable HTTPS

### Frontend

1. Build the production bundle:
   ```bash
   npm run build
   ```
2. Serve the `dist` folder with a web server (nginx, Apache, etc.)
3. Update API base URL to production backend

## License

MIT License

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request
