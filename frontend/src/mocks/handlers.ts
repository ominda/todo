import { rest } from 'msw'

// Basic handlers for frontend unit tests / MSW dev.
// These provide simple mocked responses for auth, tasks and projects used in unit tests.

export const handlers = [
  rest.post('/api/v1/auth/login', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json({ access_token: 'test-token', token_type: 'bearer', expires_in: 3600 })
    )
  }),

  rest.get('/api/v1/tasks', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json([
        { id: 't1', title: 'Mock Task 1', status: 'Not Started', user_id: 'u1' },
        { id: 't2', title: 'Mock Task 2', status: 'In Progress', user_id: 'u1' },
      ])
    )
  }),

  rest.get('/api/v1/projects', (req, res, ctx) => {
    return res(
      ctx.status(200),
      ctx.json([{ id: 'p1', name: 'Mock Project', owner_id: 'u1' }])
    )
  }),
]
