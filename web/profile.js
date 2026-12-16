/**
 * Safe client-side helpers for rendering profile status.
 */

export function renderStatusBadge(container, username, statusText) {
  const badge = document.createElement("span");
  badge.className = "status-badge";
  badge.textContent = `${username}: ${statusText}`;
  container.appendChild(badge);
}
