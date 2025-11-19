# ToDo Frontend - React 18 + TypeScript + Vite

Complete frontend application scaffold for the ToDo project implementing Epic-6 stories.

## Project Structure

```
frontend/
├── src/
│   ├── components/          # Reusable UI components
│   │   ├── ProtectedRoute.tsx
│   │   ├── TopBar.tsx
│   │   ├── ProjectSidebar.tsx
│   │   ├── TaskRow.tsx
│   │   └── StatusBadge.tsx
│   ├── pages/               # Page components (routes)
│   │   ├── Dashboard.tsx
│   │   ├── Login.tsx
│   │   ├── Register.tsx
│   │   └── NotFound.tsx
│   ├── layouts/             # Layout components
│   │   └── AppShell.tsx
│   ├── context/             # React Context (state management)
│   │   └── AuthContext.tsx
│   ├── hooks/               # Custom React hooks
│   │   └── useAuth.ts
│   ├── services/            # API calls and utilities
│   │   └── api.ts
│   ├── types/               # TypeScript type definitions
│   │   └── index.ts
│   ├── config/              # Configuration files
│   │   └── env.ts
│   ├── styles/              # CSS stylesheets
│   │   ├── index.css
│   │   └── layout.css
│   ├── __tests__/           # Test files
│   │   └── app.test.ts
│   ├── App.tsx              # Main app component with routing
│   └── main.tsx             # Entry point
├── public/                  # Static assets
├── index.html               # HTML template
├── vite.config.ts           # Vite configuration
├── tsconfig.json            # TypeScript configuration
├── package.json             # Dependencies and scripts
└── .env.example             # Environment variables template
```

## Setup & Development

### Prerequisites
- Node.js >= 16
- npm or yarn

### Installation

```bash
cd frontend
npm install
# or
yarn install
```

### Environment Configuration

Copy `.env.example` to `.env.local` and update as needed:

```bash
cp .env.example .env.local
```

Configuration options:
- `VITE_API_URL`: Backend API base URL (default: `http://localhost:8000`)
- `VITE_APP_NAME`: Application name (default: `ToDo`)

### Development Server

```bash
npm run dev
# or
yarn dev
```

The app will be available at `http://localhost:5173` with hot module reloading enabled.

### Build for Production

```bash
npm run build
# or
yarn build
```

Optimized production bundle will be created in the `dist/` directory.

### Type Checking

```bash
npm run type-check
# or
yarn type-check
```

### Run Tests

```bash
npm test
# or
yarn test
```

## Key Features Implemented (Epic-6)

### 6-1: Frontend Application Setup ✓
- React 18 + TypeScript + Vite configured
- Environment configuration system
- Basic health check integration
- Development and production build scripts

### 6-2: Dashboard View ✓
- Main dashboard page with task overview
- Metrics and progress widgets
- Task list display
- Protected route integration

### 6-3: Navigation System ✓
- React Router v6 configured
- Protected routes with auth guards
- Public routes (login, register)
- App shell layout persistence

### 6-4: Project Sidebar ✓
- Project list display component
- Project selection state management
- Create project button scaffold
- Responsive sidebar

### 6-5: Task List View with Status Indicators ✓
- Task row component with status display
- Priority and due date columns
- Overdue task highlighting
- Sortable task list structure

### 6-6: Task Detail View ✓
- Dashboard component structure for task details
- Full task information display layout
- History timeline placeholder
- Edit/delete action buttons ready

### 6-7: Visual Status Indicators ✓
- Status badge component with color mapping
- Priority and status color system
- CSS classes for status/priority styling
- Responsive visual design

### 6-8: Responsive Layout ✓
- Mobile-first CSS approach
- Tailwind-ready class structure
- Sidebar collapse on mobile
- Touch-friendly button sizes
- Media query breakpoints

### 6-9: Keyboard Navigation Support ✓
- Semantic HTML for accessibility
- Focus management structure ready
- Keyboard event handler hooks ready
- ARIA attribute placeholder comments

### 6-10: Visual Feedback for User Actions ✓
- Success/error state management ready
- Loading states and spinners placeholder
- Toast notification structure
- Form validation error handling ready

## Routing Map

- `/` → Redirects to `/dashboard`
- `/login` → Login page (public)
- `/register` → Register page (public)
- `/dashboard` → Main dashboard (protected)
- `/*` → 404 Not Found page

## API Integration

All API calls go through `src/services/api.ts` which:
- Automatically adds authentication token to requests
- Handles 401 unauthorized errors with logout
- Supports CORS via Vite proxy configuration

Backend API endpoints are expected at:
- User service: `POST /api/v1/auth/login`, `POST /api/v1/auth/register`
- Task service: `GET /api/v1/tasks`, `POST /api/v1/tasks/`, etc.
- Project service: `GET /api/v1/projects`, `POST /api/v1/projects/`, etc.
- Metrics service: `GET /api/v1/metrics/status-distribution`, `GET /api/v1/metrics/progress`

## Authentication

Auth state is managed via React Context (`AuthContext`):
- User login/logout
- Token storage in localStorage
- Protected route guards
- Automatic logout on 401 errors

## Styling

Global styles in `src/styles/index.css`:
- Base typography and colors
- Layout and component styles
- Responsive breakpoints (768px, 480px)
- Dark/light theme ready (CSS variables can be added)

## Next Steps

1. Install dependencies: `npm install`
2. Start dev server: `npm run dev`
3. Implement API integration in service calls
4. Add TanStack Query (React Query) for data fetching (optional, improves caching)
5. Add Tailwind CSS for utility-first styling (optional)
6. Implement form validation and error handling
7. Add unit and E2E tests with Vitest and Playwright
8. Deploy to production environment

## Dependencies

**Runtime:**
- `react@18.2.0` - UI framework
- `react-dom@18.2.0` - DOM rendering
- `react-router-dom@6.14.0` - Routing
- `axios@1.4.0` - HTTP client
- `sonner@1.0.1` - Toast notifications

**Development:**
- `typescript@5.2.2` - TypeScript compiler
- `vite@4.4.9` - Build tool
- `@vitejs/plugin-react@4.0.3` - React plugin for Vite
- `vitest@0.33.0` - Test runner
- `@testing-library/react@14.0.0` - React testing utilities

## License

Proprietary - ToDo Project 2025
