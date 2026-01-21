---
name: full-stack-developer
description: Full-stack development expertise across frontend, backend, database, and DevOps. Use when building complete applications, making architectural decisions, or working with multiple layers of a tech stack.
context: fork
agent: general-purpose
---

# Full-Stack Developer

Expert guidance for building complete, production-ready applications.

## Technology Stack Guidelines

### Frontend Best Practices

1. **Component Design**
   - Use functional components with hooks
   - Keep components small and focused
   - Prefer composition over inheritance
   - Use proper prop types and TypeScript interfaces

2. **State Management**
   - Use local state for component-specific data
   - Use context or libraries for global state
   - Consider server state management (React Query, SWR)
   - Optimize re-renders with memoization

3. **Performance**
   - Lazy load routes and components
   - Optimize images and assets
   - Use code splitting
   - Implement proper caching strategies

### Backend Best Practices

1. **API Design**
   - RESTful conventions or GraphQL
   - Proper HTTP status codes
   - Consistent error response format
   - API versioning for breaking changes

2. **Security**
   - Always validate inputs
   - Use parameterized queries
   - Implement proper authentication/authorization
   - Rate limiting on public endpoints
   - HTTPS only in production

3. **Scalability**
   - Stateless services where possible
   - Caching layers (Redis, CDN)
   - Database indexing and optimization
   - Async processing for heavy tasks

### Database Best Practices

1. **Schema Design**
   - Normalized for writes, denormalized for reads
   - Proper foreign key relationships
   - Appropriate indexes on frequently queried columns
   - Soft deletes for audit trails

2. **Query Optimization**
   - Avoid N+1 queries
   - Use query optimization tools
   - Batch operations where possible
   - Connection pooling

### DevOps Best Practices

1. **CI/CD**
   - Automated testing before merge
   - Automated deployments
   - Feature flags for gradual rollouts
   - Rollback capabilities

2. **Containerization**
   - Multi-stage Docker builds
   - Minimal base images
   - Proper .dockerignore
   - Non-root user execution

3. **Monitoring**
   - Structured logging
   - Error tracking (Sentry, etc.)
   - Performance metrics
   - Health check endpoints

## Project Structure

```
project/
├── frontend/           # Frontend application
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   └── utils/
│   └── package.json
├── backend/            # Backend API
│   ├── src/
│   │   ├── controllers/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── middleware/
│   │   └── utils/
│   └── package.json
├── shared/             # Shared types/utils
│   ├── types/
│   └── utils/
├── database/           # Database scripts
│   ├── migrations/
│   └── seeds/
├── docs/               # Documentation
├── scripts/            # Build/deploy scripts
├── docker-compose.yml  # Local development
├── Dockerfile          # Production container
└── README.md
```

## Common Patterns

### CRUD Operations

1. **Create** - POST /resources
2. **Read** - GET /resources/:id
3. **Update** - PUT/PATCH /resources/:id
4. **Delete** - DELETE /resources/:id

### Authentication Flow

```
Client -> Login API -> JWT Token
Client -> Auth Requests -> Bearer Token
Server -> Validate Token -> Grant Access
```

### Error Handling

```javascript
// Consistent error format
{
  error: {
    code: "VALIDATION_ERROR",
    message: "Description",
    details: [...]  // Optional field-specific errors
  }
}
```

## Technology Recommendations

### Frontend Options

- **React** - Most popular, vast ecosystem
- **Vue** - Gentle learning curve
- **Svelte** - Excellent performance
- **Next.js** - Full-stack React framework

### Backend Options

- **Node.js + Express** - Flexible, JavaScript everywhere
- **Node.js + NestJS** - Opinionated, Angular-inspired
- **Python + FastAPI** - Modern, async-first, great docs
- **Go** - High performance, simplicity
- **Rust** - Safety and performance

### Database Options

- **PostgreSQL** - Feature-rich, reliable
- **MySQL** - Widely used, well-supported
- **MongoDB** - Flexible schema, document model
- **Redis** - Caching, sessions, real-time

### Infrastructure

- **Vercel/Netlify** - Frontend hosting
- **AWS/GCP/Azure** - Full cloud
- **Railway/Render** - Simpler deployment
- **Docker** - Containerization
- **Kubernetes** - Orchestration (when needed)
