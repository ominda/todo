Title: 6-10 - Visual feedback for user actions
Status: ready-for-dev

Summary:
Implement comprehensive feedback mechanisms (toasts, loading spinners, animations, placeholders) for all user interactions to ensure clear communication of success, error, and loading states.

Acceptance criteria:
- Success actions (create task, update project, etc.) show a green toast notification with a checkmark and message.
- Error actions show a red toast notification with an error icon and message.
- Loading states display spinners or skeleton screens during API calls.
- Form submissions disable buttons and show loading spinner during request.
- Optimistic updates: UI updates immediately; on error, revert with error toast.
- Animations (fade, slide, pulse) provide visual feedback for state changes.
- Toast notifications auto-dismiss after 3-5 seconds; have a close button.
- Hover/focus states on buttons, links, and form inputs.
- Disabled buttons have reduced opacity and no cursor change (visual feedback).
- Delete confirmations use a modal dialog with clear warning text.

Implementation tasks:
1. Choose a toast library: React Toastify, Sonner, react-hot-toast, or build a simple context-based system.
2. Create `src/context/ToastContext.tsx` or integrate chosen library into the app.
3. Create `src/hooks/useToast.ts` hook to easily trigger toasts from any component.
4. Add a `<ToastContainer />` to the root layout.
5. Create `src/components/LoadingSpinner.tsx` for loading states.
6. Create `src/components/SkeletonLoader.tsx` for placeholder content during data fetch.
7. Create `src/components/ConfirmationModal.tsx` for delete/destructive confirmations.
8. Update all API call locations to handle loading, success, and error states with appropriate toasts.
9. Add CSS transitions/animations for smooth state changes (buttons, modals, toasts).
10. Test user flow: create task -> success toast, delete task -> confirm modal -> success toast.
11. Add loading spinner to form submit buttons during request.

Dev notes:
- Toast library choice: Sonner is modern and performant; React Toastify is widely used.
- Optimistic updates: update local state immediately, then call API; if API fails, show error toast and revert state.
- Loading spinner: use a circular spinner, progress bar, or skeleton matching the content shape.
- Delete confirmations: always require explicit user action (e.g., typing "DELETE" or button click).
- Animations: use CSS transitions (150-300ms is typical) or a library like Framer Motion for complex animations.

Verification:
- All user actions (create, update, delete) show appropriate feedback (success, error, loading).
- Toasts display and auto-dismiss correctly.
- Loading states appear during API calls and disappear when complete.
- Delete confirmations are shown and require confirmation.
- Animations play smoothly and enhance UX without being distracting.
- Error messages are clear and actionable.
- Optimistic updates work and revert correctly on error.

