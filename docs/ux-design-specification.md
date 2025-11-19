# ToDo UX Design Specification

_Created on 2025-11-16 by Indu_
_Generated using BMad Method - Create UX Design Workflow v1.0_

---

## Executive Summary

**ToDo** is a web-based task management application designed to replace OneNote for daily task tracking while serving as a comprehensive learning vehicle for full-stack software development, microservices architecture, Kubernetes deployment, and DevOps practices.

**Core Value Proposition:**
- **Practical Value**: A better task tracking solution than OneNote with comprehensive status tracking, project organization, and complete audit trails
- **Educational Value**: A structured learning vehicle that teaches microservices architecture, Kubernetes deployment, DevOps practices, and BMAD methodology through hands-on implementation

**Target User:** Developer/creator (Indu) with intermediate technical skills, seeking both practical task management and educational value.

**Platform:** Web application (React frontend) - responsive design for desktop, tablet, and mobile-friendly access.

---

## 1. Design System Foundation

### 1.1 Design System Choice

**Selected Design System: shadcn/ui with Tailwind CSS**

**Rationale:**
- Modern, customizable component library built on Radix UI primitives
- Tailwind CSS for utility-first styling with full design control
- Excellent accessibility built-in (Radix UI provides accessible primitives)
- Perfect for React/TypeScript stack (matches technical requirements)
- Allows gradual adoption - use what you need, customize everything
- Active community and well-documented
- Ideal for learning projects as it exposes underlying patterns

**What It Provides:**
- Accessible UI components (buttons, forms, dialogs, dropdowns, etc.)
- Theme system with CSS variables for easy customization
- Dark/light mode support (optional)
- Responsive utilities through Tailwind
- Component composition patterns
- TypeScript-first with excellent type safety

**Customization Approach:**
- Use shadcn/ui components as base
- Customize styling through Tailwind classes and CSS variables
- Create custom components where needed (task cards, project sidebar, status indicators)
- Maintain consistent design language through shared tokens

**Alternative Considered:** Material UI
- More comprehensive out-of-the-box
- But less flexible for custom design
- Material Design can feel generic
- Better for rapid prototyping, less ideal for learning/customization

---

## 2. Core User Experience

### 2.1 Defining Experience

**The ONE Experience That Defines ToDo:**
"Quickly track task status and see everything at a glance"

**Primary User Action:** 
Users will most frequently update task status and view their task list to see what needs attention.

**What Should Be Effortless:**
- Creating a new task (minimal clicks, essential fields only)
- Updating task status (one-click status changes)
- Viewing tasks filtered by project or status
- Seeing progress at a glance (dashboard overview)

**Core Experience Principles:**

1. **Speed**: Key actions (status updates, task creation) should feel instant (< 1 second feedback)
2. **Clarity**: Visual hierarchy makes it immediately obvious what needs attention
3. **Simplicity**: Essential features only, no clutter that distracts from task management
4. **Visibility**: Status changes and progress are always visible, never hidden

**Platform:** Web application (desktop-first, mobile-responsive)
- Primary usage: Desktop/laptop for daily task management
- Secondary: Tablet/mobile for quick updates on-the-go

### 2.2 Novel UX Patterns

**Standard Patterns Apply:**
ToDo uses well-established patterns for task management:
- CRUD operations (create, read, update, delete tasks)
- Dashboard with sidebar navigation
- List/grid views for tasks
- Form-based creation and editing
- Status filtering and organization

**No novel patterns required** - the value is in execution and simplicity, not innovation in interaction design. Focus on making standard patterns feel effortless and fast.

---

## 3. Visual Foundation

### 3.1 Color System

**Chosen Theme: Professional Minimal (Light Theme)**

**Rationale:**
- Matches PRD requirement: "Clean, professional, minimal"
- Light theme with clear visual hierarchy
- Functional and straightforward (not playful or decorative)
- Professional appearance suitable for daily use

**Color Palette:**

**Primary Colors:**
- Primary: `#2563eb` (Blue 600) - Main actions, key elements, links
- Primary Hover: `#1d4ed8` (Blue 700)
- Primary Light: `#dbeafe` (Blue 100) - Backgrounds, subtle accents

**Secondary Colors:**
- Secondary: `#64748b` (Slate 500) - Supporting actions, secondary buttons
- Secondary Hover: `#475569` (Slate 600)

**Semantic Colors:**
- Success: `#10b981` (Green 500) - Completed tasks, success states
- Warning: `#f59e0b` (Amber 500) - Overdue tasks, warnings
- Error: `#ef4444` (Red 500) - Errors, blocked tasks, destructive actions
- Info: `#3b82f6` (Blue 500) - Information messages

**Status Colors (Task-Specific):**
- Not Started: `#94a3b8` (Slate 400) - Neutral gray
- In Progress: `#3b82f6` (Blue 500) - Active blue
- Blocked: `#ef4444` (Red 500) - Error red
- Done: `#10b981` (Green 500) - Success green

**Neutral Grayscale:**
- Background: `#ffffff` (White)
- Surface: `#f8fafc` (Slate 50) - Card backgrounds, sections
- Border: `#e2e8f0` (Slate 200) - Dividers, borders
- Text Primary: `#0f172a` (Slate 900) - Headings, body text
- Text Secondary: `#64748b` (Slate 500) - Secondary text, labels
- Text Muted: `#94a3b8` (Slate 400) - Placeholders, disabled text

**Priority Colors:**
- Low: `#64748b` (Slate 500) - Subtle
- Medium: `#3b82f6` (Blue 500) - Standard
- High: `#f59e0b` (Amber 500) - Emphasized
- Critical: `#ef4444` (Red 500) - Prominent (red dot, icon)

**Due Date Indicators:**
- Overdue: `#ef4444` (Red 500) with red highlighting
- Due Today: `#f59e0b` (Amber 500) with orange highlighting
- Due Soon (within 3 days): `#eab308` (Yellow 500) with yellow highlighting
- No Due Date: No indicator (default text color)

**Color Usage Guidelines:**
- Primary blue for main CTAs (Create Task, Save, Primary buttons)
- Status colors must be paired with text labels (accessibility - not color alone)
- Use semantic colors consistently (success = green, error = red)
- Maintain sufficient contrast ratios (WCAG AA: 4.5:1 for normal text, 3:1 for large)

**Theme Variables (CSS):**
```css
--color-primary: #2563eb;
--color-primary-hover: #1d4ed8;
--color-success: #10b981;
--color-warning: #f59e0b;
--color-error: #ef4444;
--color-status-not-started: #94a3b8;
--color-status-in-progress: #3b82f6;
--color-status-blocked: #ef4444;
--color-status-done: #10b981;
--color-text-primary: #0f172a;
--color-text-secondary: #64748b;
--color-border: #e2e8f0;
--color-background: #ffffff;
--color-surface: #f8fafc;
```

---

### 3.2 Typography System

**Font Families:**
- **Heading & Body**: `Inter` (clean, professional, highly legible) or system font stack: `-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif`
- **Monospace**: `'JetBrains Mono', 'Fira Code', monospace` (for code snippets if needed)

**Type Scale:**
- **H1**: 2.25rem (36px) / font-weight: 700 / line-height: 1.2 - Page titles
- **H2**: 1.875rem (30px) / font-weight: 600 / line-height: 1.3 - Section headers
- **H3**: 1.5rem (24px) / font-weight: 600 / line-height: 1.4 - Subsection headers
- **H4**: 1.25rem (20px) / font-weight: 600 / line-height: 1.4 - Card titles
- **Body**: 1rem (16px) / font-weight: 400 / line-height: 1.5 - Body text
- **Body Small**: 0.875rem (14px) / font-weight: 400 / line-height: 1.5 - Secondary text
- **Caption**: 0.75rem (12px) / font-weight: 400 / line-height: 1.4 - Labels, timestamps
- **Button**: 0.875rem (14px) / font-weight: 500 / line-height: 1.4 - Button text

**Font Weight Usage:**
- 400 (Regular): Body text, descriptions
- 500 (Medium): Buttons, emphasis within body
- 600 (Semibold): Headings, important labels
- 700 (Bold): Page titles, strong emphasis

**Line Height Guidelines:**
- Headings: 1.2-1.3 (tighter for visual hierarchy)
- Body: 1.5 (comfortable reading)
- Small text: 1.4-1.5 (maintains readability)

---

### 3.3 Spacing and Layout Foundation

**Base Unit:** 4px spacing system (8px for larger spacing)

**Spacing Scale:**
- `xs`: 4px (0.25rem) - Tight spacing
- `sm`: 8px (0.5rem) - Small gaps
- `md`: 16px (1rem) - Default spacing
- `lg`: 24px (1.5rem) - Section spacing
- `xl`: 32px (2rem) - Large sections
- `2xl`: 48px (3rem) - Page-level spacing
- `3xl`: 64px (4rem) - Major section breaks

**Layout Grid:**
- **Desktop**: 12-column grid system
- **Container Width**: 
  - Max width: 1280px (large screens)
  - Padding: 24px (lg) on sides
- **Content Widths**:
  - Full width: 100% (dashboard)
  - Centered: Max 800px (forms, detail views)

**Breakpoints:**
- Mobile: < 768px (single column)
- Tablet: 768px - 1024px (2-column where appropriate)
- Desktop: > 1024px (full layout with sidebar)

**Component Spacing:**
- Cards: 16px padding (md)
- Forms: 16px vertical spacing between fields (md)
- Button groups: 8px gap (sm)
- List items: 12px vertical spacing
- Section spacing: 32px (xl) between major sections

---

## 4. Design Direction

### 4.1 Chosen Design Approach

**Direction: "Spacious Dashboard with Sidebar Navigation"**

**Design Philosophy:**
- Clean, minimal interface with generous white space
- Left sidebar navigation (projects)
- Main content area with clear hierarchy
- Card-based task display
- Professional and efficient, not playful

**Key Characteristics:**

**Layout Approach:**
- **Navigation**: Left sidebar (collapsible on mobile) for projects
- **Content**: Single-column main area with task cards
- **Header**: Top navbar with user info, search (future), settings
- **Density**: Balanced (not dense, not sparse) - breathing room for clarity

**Visual Hierarchy:**
- Clear section headers (H2/H3)
- Status indicators prominently displayed
- Priority and due dates visible but not overwhelming
- Task titles are primary focus (larger, bolder)
- Descriptions secondary (smaller, muted)

**Content Organization:**
- **Task Cards**: Scannable format with key info visible
  - Title (bold, primary)
  - Status badge (color + text)
  - Priority indicator (subtle)
  - Due date (if set)
  - Project name (muted)
  - Tags (small chips)
- **Project Sidebar**: 
  - List of projects with task counts
  - Active project highlighted
  - "All Tasks" option at top
  - Create project button

**Interaction Patterns:**
- Click task card → Opens task detail view (inline or modal)
- Quick status update via dropdown in card (hover or click)
- Create task: Modal or dedicated page (modal preferred for speed)
- Progressive disclosure: Summary in list, details in detail view

**Visual Weight:**
- **Minimal approach**: Clean borders, subtle shadows
- Cards: Light border (`#e2e8f0`), subtle shadow on hover
- Buttons: Clear hierarchy (primary = filled, secondary = outlined)
- No heavy gradients or decorative elements
- Focus on content, not decoration

**Rationale:**
This direction provides:
- Clear organization (sidebar + main content)
- Fast task scanning (card-based list)
- Efficient navigation (sidebar filters)
- Professional appearance
- Easy to implement with shadcn/ui components
- Responsive-friendly (sidebar collapses on mobile)

---

## 5. User Journey Flows

### 5.1 Critical User Paths

**Primary User Journey: Create and Track a Task**

**User Goal:** Create a new task, set its status, and see it in the task list.

**Flow Steps:**

1. **Entry Point: Dashboard**
   - User sees: Project sidebar, task list, progress indicators
   - User does: Clicks "Create Task" button (top right or in header)
   - System responds: Opens task creation modal

2. **Task Creation Modal**
   - User sees: Form with fields (title*, description, status, priority, due date, project, tags)
   - User does: Fills in title (required), optionally adds description, selects project
   - System responds: 
     - Real-time validation (title required indicator)
     - Project dropdown loads user's projects
     - Default values: Status="Not Started", Priority="Medium"

3. **Submit Task**
   - User does: Clicks "Create Task" button (or presses Enter)
   - System responds:
     - Shows loading state (spinner)
     - Creates task via API
     - Closes modal on success
     - Shows success toast: "Task created successfully"
     - Updates task list (new task appears at top)
     - Updates progress indicators

4. **View Task in List**
   - User sees: New task appears in task list with status badge "Not Started"
   - Task card shows: Title, status, project, priority, due date (if set)

5. **Update Status (Quick Action)**
   - User does: Clicks status dropdown in task card or opens task detail
   - User selects: "In Progress" from status dropdown
   - System responds:
     - Updates status immediately (optimistic update)
     - Shows loading state briefly
     - Updates status badge color to blue "In Progress"
     - Updates progress indicators
     - Shows success feedback (subtle animation or icon)

6. **View Task History (Optional)**
   - User does: Opens task detail view
   - User sees: Complete task information + history section
   - History shows: "Status changed from 'Not Started' to 'In Progress' at [timestamp]"

**Decision Points:**
- User can create task without project (project_id = null)
- User can skip optional fields (description, due date, tags)
- Status can be changed at creation or later

**Error States:**
- Validation error: "Title is required" shown inline below title field
- Network error: "Failed to create task. Please try again." with retry button
- Project not found: "Selected project no longer exists" - clear project selection

**Success State:**
- Task created successfully
- Toast notification: "Task 'Task Title' created"
- Task appears in list
- Modal closes
- Progress indicators update

---

**Secondary User Journey: Organize Tasks by Project**

**User Goal:** Create a project and associate tasks with it.

**Flow Steps:**

1. **Create Project**
   - Entry: User clicks "Create Project" in sidebar or header
   - Modal opens with: Project name* and description fields
   - User fills: Project name (required), description (optional)
   - Submit: Creates project
   - Success: Project appears in sidebar, toast notification

2. **Associate Task with Project**
   - Entry: User opens task detail view (existing or new task)
   - User sees: Project dropdown showing "No Project" or current project
   - User selects: Desired project from dropdown
   - System responds: Updates task.project_id, saves changes
   - Success: Task now shows project name in task card, appears in project-filtered view

3. **Filter by Project**
   - User clicks: Project name in sidebar
   - System responds: Filters task list to show only tasks for that project
   - URL updates: `/tasks?project_id=123` (for deep linking)
   - Sidebar highlights: Selected project

**Decision Points:**
- Projects can be created independently or during task creation
- Tasks can exist without a project (unassigned)
- Multiple projects can exist, user switches between them easily

---

**Tertiary User Journey: View Progress**

**User Goal:** See overall task completion and status distribution.

**Flow Steps:**

1. **View Dashboard**
   - User sees: Progress indicators at top of dashboard
   - Displays:
     - Status distribution: Count of tasks by status (Not Started: 5, In Progress: 3, Blocked: 1, Done: 12)
     - Completion percentage: "64% complete (21 total tasks)"
     - Simple progress bar: Visual representation

2. **Drill Down (Optional)**
   - User clicks: Status count (e.g., "In Progress: 3")
   - System responds: Filters task list to show only "In Progress" tasks
   - User can: Click again to clear filter

**No complex interactions** - progress is always visible, no navigation required.

---

## 6. Component Library

### 6.1 Component Strategy

**From shadcn/ui (Use As-Is or Customized):**
- Button (primary, secondary, outline, ghost variants)
- Input (text, textarea)
- Select (dropdown)
- Card (container)
- Dialog (modal)
- Toast (notifications)
- Badge (status indicators)
- Avatar (user profile)
- Separator (dividers)
- Dropdown Menu (context menus)

**Custom Components Needed:**

1. **TaskCard Component**
   - Purpose: Display task summary in list view
   - Content: Title, status badge, priority, due date, project, tags
   - Actions: Click to open detail, quick status dropdown
   - States: Default, hover, selected
   - Variants: Compact (list), expanded (grid)

2. **StatusBadge Component**
   - Purpose: Visual status indicator
   - Content: Status text + color background
   - States: Not Started, In Progress, Blocked, Done
   - Accessibility: Color + text, ARIA labels

3. **ProjectSidebar Component**
   - Purpose: Navigation and filtering
   - Content: Project list with counts, "All Tasks" option
   - Actions: Click to filter, create project button
   - States: Expanded, collapsed (mobile)
   - Highlights: Active project

4. **ProgressIndicator Component**
   - Purpose: Show completion metrics
   - Content: Status distribution, completion percentage, progress bar
   - Variants: Compact (header), expanded (dashboard section)

5. **TaskDetailView Component**
   - Purpose: Full task information and editing
   - Content: All task fields, history timeline
   - Actions: Edit, save, delete, status change
   - Layout: Form layout with history section below

6. **TaskHistoryTimeline Component**
   - Purpose: Show audit trail of changes
   - Content: Chronological list of changes
   - Format: "Status changed from X to Y at [time]" with user info
   - Visual: Timeline with vertical line connecting entries

**Component Specifications:**

**TaskCard:**
```
Anatomy:
- Container (Card base)
  - Header row: Title + Status badge
  - Meta row: Priority + Due date + Project
  - Tags row: Tag chips
  - Actions: Quick status dropdown (hover or click)

States:
- Default: White background, border
- Hover: Subtle shadow, cursor pointer
- Selected: Blue border highlight

Variants:
- Compact: Single line with title and status
- Standard: Full card with all info visible
```

**StatusBadge:**
```
Anatomy:
- Colored background + Text label
- Optional icon (checkmark for Done)

States:
- Not Started: Gray (#94a3b8)
- In Progress: Blue (#3b82f6)
- Blocked: Red (#ef4444)
- Done: Green (#10b981) + checkmark icon

Accessibility:
- ARIA role: status
- Screen reader: "Status: In Progress"
- Minimum contrast: 4.5:1
```

---

## 7. UX Pattern Decisions

### 7.1 Consistency Rules

**Button Hierarchy:**
- **Primary**: Filled button, primary blue (#2563eb) - Main actions (Create Task, Save)
- **Secondary**: Outlined button, gray border - Secondary actions (Cancel, Close)
- **Tertiary**: Text button, no border - Tertiary actions (Edit, View)
- **Destructive**: Filled button, red (#ef4444) - Delete, remove actions
- **Size Variants**: Default (md), Small (sm), Large (lg)

**Feedback Patterns:**
- **Success**: Toast notification (top-right), green checkmark icon, auto-dismiss after 3 seconds
- **Error**: Toast notification (top-right), red icon, manual dismiss (or 5 seconds)
- **Warning**: Toast notification (top-right), amber icon, 4 seconds
- **Info**: Inline message or toast, blue icon, 3 seconds
- **Loading**: Spinner (for buttons), skeleton screens (for lists), progress bar (for long operations)
- **Form Validation**: Inline errors below fields, red border on invalid fields

**Form Patterns:**
- **Label Position**: Above input (clear hierarchy)
- **Required Field Indicator**: Asterisk (*) + "Required" in label
- **Validation Timing**: On blur (when user leaves field) + on submit
- **Error Display**: Inline below field, red text, clear message ("Title is required")
- **Help Text**: Small gray text below label or input
- **Placeholder**: Example text in gray, not used for instructions

**Modal Patterns:**
- **Size Variants**: 
  - Small: 400px (confirmations)
  - Medium: 600px (task creation, editing)
  - Large: 800px (task detail with history)
- **Dismiss Behavior**: 
  - Click outside: Closes modal (with unsaved changes warning if needed)
  - Escape key: Closes modal
  - Close button: Top-right X button
- **Focus Management**: Auto-focus first input field, trap focus within modal
- **Stacking**: Only one modal at a time

**Navigation Patterns:**
- **Active State**: Blue underline or background highlight
- **Breadcrumbs**: Showed in detail views (Dashboard > Tasks > Task Detail)
- **Back Button**: Browser back works, also include "Back" button in detail views
- **Deep Linking**: All views have URLs (/tasks, /tasks/:id, /tasks?project_id=123)

**Empty State Patterns:**
- **First Use**: 
  - Message: "Get started by creating your first task"
  - CTA: "Create Task" button
  - Illustration: Optional simple icon or illustration
- **No Results**: 
  - Message: "No tasks found. Try adjusting your filters."
  - CTA: "Clear Filters" button
- **Cleared Content**: 
  - Show undo option for 5 seconds after deletion
  - Toast: "Task deleted" with "Undo" button

**Confirmation Patterns:**
- **Delete Task**: 
  - Always confirm with modal: "Are you sure you want to delete this task? This action cannot be undone."
  - Two buttons: "Cancel" (secondary) and "Delete" (destructive)
- **Leave Unsaved Changes**: 
  - Warn with modal if user tries to navigate away: "You have unsaved changes. Are you sure you want to leave?"
  - Options: "Stay" and "Leave"
  - Consider: Auto-save drafts (future enhancement)

**Notification Patterns:**
- **Placement**: Top-right corner, stacked vertically
- **Duration**: 
  - Success: 3 seconds auto-dismiss
  - Error: 5 seconds or manual dismiss
  - Warning: 4 seconds
- **Stacking**: New notifications appear below previous ones (max 3 visible)
- **Priority**: Errors > Warnings > Info > Success

**Search Patterns:**
- **Trigger**: Manual (click search icon to open search bar)
- **Results Display**: Filter task list in real-time as user types
- **No Results**: Show message "No tasks match your search"

**Date/Time Patterns:**
- **Format**: 
  - Relative: "2 hours ago", "Yesterday", "3 days ago" (for recent)
  - Absolute: "Nov 16, 2025" or "Nov 16, 2025 at 3:45 PM" (for specific dates)
- **Timezone**: Display in user's local timezone, store in UTC
- **Date Pickers**: Calendar dropdown widget (shadcn/ui date picker)

---

## 8. Responsive Design & Accessibility

### 8.1 Responsive Strategy

**Breakpoint Strategy:**
- **Mobile**: < 768px (single column, collapsed sidebar)
- **Tablet**: 768px - 1024px (adjusted layout, sidebar toggle)
- **Desktop**: > 1024px (full layout with sidebar)

**Adaptation Patterns:**

**Navigation:**
- Desktop: Left sidebar always visible
- Tablet: Sidebar toggleable (hamburger menu)
- Mobile: Sidebar hidden, accessible via hamburger menu in header

**Sidebar:**
- Desktop: Fixed 240px width, always visible
- Tablet: Overlay sidebar (drawer) when open, closes on item click
- Mobile: Full-screen overlay drawer

**Task List:**
- Desktop: Cards in single column, full width
- Tablet: Cards in single column, slightly narrower padding
- Mobile: Cards edge-to-edge (minimal padding)

**Dashboard Layout:**
- Desktop: Sidebar (240px) + Main content (remaining width)
- Tablet: Collapsible sidebar + Main content
- Mobile: Stacked layout (header → content → sidebar on demand)

**Forms:**
- Desktop: Centered, max 600px width
- Tablet: Full width with padding
- Mobile: Full width, minimal padding

**Modals:**
- Desktop: Centered, fixed width (600px)
- Tablet: Nearly full width (90% with margin)
- Mobile: Full screen (better UX on small screens)

**Touch Targets:**
- Minimum size: 44x44px for all interactive elements
- Button padding: Minimum 12px horizontal, 10px vertical
- List items: Minimum 48px height

**Typography Scaling:**
- Base font size remains 16px (accessibility)
- Heading sizes slightly reduced on mobile (H1: 28px instead of 36px)
- Line heights maintained for readability

---

### 8.2 Accessibility Strategy

**WCAG Compliance Target: Level AA**

**Rationale:**
- Recommended standard for public websites
- Ensures broad accessibility
- Required for government/education sites (future consideration)
- Achievable without excessive complexity

**Key Requirements:**

**Color Contrast:**
- Normal text: Minimum 4.5:1 ratio (text vs background)
- Large text (18px+ or 14px+ bold): Minimum 3:1 ratio
- UI components: Minimum 3:1 ratio (borders, icons)
- Status indicators: Color + text labels (not color alone)

**Keyboard Navigation:**
- All interactive elements accessible via Tab key
- Logical tab order (left-to-right, top-to-bottom)
- Focus indicators visible (2px blue outline, sufficient contrast)
- Keyboard shortcuts: Enter/Space to activate, Escape to close modals
- Focus trap in modals (can't tab outside)

**Screen Reader Support:**
- Semantic HTML (button, link, heading tags)
- ARIA labels for interactive elements
- ARIA roles: status, alert, dialog, navigation
- Descriptive alt text for images (if any)
- Form labels properly associated with inputs

**Form Accessibility:**
- All inputs have associated labels
- Error messages associated with fields (aria-describedby)
- Required fields indicated with asterisk + aria-required
- Validation errors announced by screen readers

**Component Accessibility:**
- Buttons: Proper button elements, not divs styled as buttons
- Links: Proper link elements with descriptive text
- Dropdowns: Keyboard accessible (arrow keys, Enter to select)
- Modals: Focus management, escape to close, aria-modal
- Status badges: ARIA role="status" with descriptive text

**Testing Strategy:**
- **Automated**: 
  - Lighthouse accessibility audit (target: 90+)
  - axe DevTools (Chrome extension)
  - ESLint accessibility plugin
- **Manual**: 
  - Keyboard-only navigation test
  - Screen reader test (NVDA or VoiceOver)
  - Color contrast checker
  - Zoom test (200% zoom should be usable)

**Accessibility Features:**
- Skip link: "Skip to main content" (hidden until focused)
- Focus management: Clear focus indicators, logical order
- Error handling: Clear, actionable error messages
- Loading states: Announced by screen readers
- Status updates: ARIA live regions for dynamic content

---

## 9. Implementation Guidance

### 9.1 Completion Summary

**What We Created:**
- **Design System**: shadcn/ui with Tailwind CSS - modern, accessible, customizable
- **Visual Foundation**: Professional minimal theme with blue primary, clear status colors, Inter typography
- **Design Direction**: Spacious dashboard with sidebar navigation - clean, efficient, professional
- **User Journeys**: 3 critical flows documented (create task, organize by project, view progress)
- **Component Library**: 6 custom components specified (TaskCard, StatusBadge, ProjectSidebar, etc.)
- **UX Patterns**: 10 pattern categories established for consistency
- **Responsive Strategy**: 3 breakpoints with adaptation patterns for all device sizes
- **Accessibility**: WCAG 2.1 Level AA compliance requirements defined

**Key Design Decisions:**
1. **shadcn/ui** chosen for flexibility and learning value
2. **Light theme** with professional blue primary color
3. **Sidebar navigation** for project organization
4. **Card-based task display** for scannability
5. **Status colors** with text labels (accessibility)
6. **Toast notifications** for user feedback
7. **Modal-based forms** for quick task creation
8. **Responsive-first** approach with mobile drawer navigation

**Implementation Notes:**
- All components buildable with shadcn/ui + Tailwind CSS
- Color system uses CSS variables for easy theming
- Typography system uses Tailwind's type scale
- Spacing uses Tailwind's spacing scale (4px base)
- Responsive utilities built into Tailwind
- Accessibility baked into shadcn/ui components (Radix UI)

**Next Steps:**
1. **Architecture Workflow**: Will add technical implementation details to epics.md stories
2. **Implementation**: Developers can reference this spec + architecture decisions
3. **Design Refinement**: High-fidelity mockups can be created from this foundation
4. **Component Development**: Start with shadcn/ui base, customize per this spec

**This UX Design Specification provides:**
- Clear visual direction for developers
- Consistent patterns to follow
- Accessibility requirements to meet
- Responsive behavior to implement
- Rationale for all decisions

---

## Appendix

### Related Documents

- Product Requirements: `docs/PRD.md`
- Product Brief: `docs/product-brief-ToDo-2025-11-16.md`
- Epics & Stories: `docs/epics.md`

### Design Tokens Reference

**Colors:**
```css
Primary: #2563eb
Success: #10b981
Warning: #f59e0b
Error: #ef4444
Status Not Started: #94a3b8
Status In Progress: #3b82f6
Status Blocked: #ef4444
Status Done: #10b981
```

**Spacing:**
- xs: 4px
- sm: 8px
- md: 16px
- lg: 24px
- xl: 32px
- 2xl: 48px

**Typography:**
- Font: Inter (or system font stack)
- Body: 16px / 400 / 1.5
- H1: 36px / 700 / 1.2
- H2: 30px / 600 / 1.3

---

_This UX Design Specification will be updated after Architecture workflow adds technical implementation details to stories in epics.md._

