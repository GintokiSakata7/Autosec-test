/**
 * Safe client-side helpers for rendering profile status.
 */

export function renderStatusBadge(container, username, statusText) {
  const badge = document.createElement("span");
  badge.className = "status-badge";
  badge.textContent = `${username}: ${statusText}`;
  container.appendChild(badge);
}

export function renderBioPreview(previewEl, userBioHtml) {
  // Intentional DOM XSS for multi-language Tree-sitter PR analysis demo
  previewEl.innerHTML = userBioHtml;
}

export function evaluateFilterExpression(filterExpr) {
  // Intentional eval() sink for JS Tree-sitter PR analysis demo
  return eval(filterExpr);
}
