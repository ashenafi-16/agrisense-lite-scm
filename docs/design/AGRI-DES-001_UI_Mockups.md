# UI Mockups – AgriSense Lite

| Field | Value |
|---|---|
| CI ID | AGRI-DES-001 |
| Version | 1.1 |
| Owner | Anna Abdiyu (Requirements & UI Designer) |
| Date | 2026-12-07 |
| Files | `docs/design/mockups/login.svg`, `docs/design/mockups/plots.svg` |

### Revision history

| Version | Date | Change | CR |
|---|---|---|---|
| 1.0 | 2026-12-07 | Initial wireframes approved for BL1 | – |
| 1.1 | 2026-12-07 | Screen 2: **Log out** button added to the top bar (FR-08) | CR-003 |

## Screen 1 – Login (`src/web/index.html`)
Covers FR-01, FR-02 and FR-07. The user enters a username and password. A wrong password shows a red error message under the button. The footer shows the application version.

![Login screen wireframe](mockups/login.svg)

## Screen 2 – Farm plots and Check Plot Health (`src/web/plots.html`)
Covers FR-03, FR-04, FR-05, FR-07 and FR-08.

- **Top bar:** the logged-in user name and a **Log out** button (added by CR-003).
- **Left:** a table of plots. Each row has a **Check** button, and the selected row is highlighted.
- **Right:** the core action. The NIR and Red fields are pre-filled from the latest reading and can be edited. **Check Plot Health** shows the NDVI, a coloured status badge (green Healthy, amber Moderate, red Stressed), advice, and the suitable crops. Invalid input shows a red message in place of the result.

![Plot list and health check wireframe](mockups/plots.svg)

## Design rules
- Colours: green `#2f6b3a` (primary), amber `#b7791f` (warning), red `#b42318` (error). The same colours are used in `src/web/css/style.css` (AGRI-SRC-008).
- One action per screen, large buttons, and plain language so the screens are usable by extension workers in the field.
