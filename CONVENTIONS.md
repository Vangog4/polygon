# Odoo 19 Development Conventions

## 1. Module Structure
- Always use standard Odoo module structure.
- Prepend custom modules with `polygon_`.

## 2. Python Coding Style
- Follow Odoo's Python guidelines (PEP 8 with Odoo specifics).
- Use type hints where applicable.

## 3. XML/Views
- Keep views clean and inherited where possible.
- Use `id` naming convention: `model_name_view_type`.

## 5. Architectural Decisions Journal (Logseq)

### 2026-05-16: Shmalyai Project Initialization & Perfection
- **Infrastructure:**
    - Deployment via Podman with **Static IP binding** (Odoo: 172.30.0.100, Postgres: 172.30.0.200) to prevent Nginx 502 errors.
    - Nginx Proxy Manager configured with **Let's Encrypt SSL** for `polygon.amanita.su`.
- **Core ERP Logic:**
    - Implemented 6 modules: `core`, `mrp`, `sales`, `fleet`, `website`, `events`.
    - Automated `shmalyai.device` creation from `stock.move` (serial number tracking).
    - Configured **Phantom BoMs** for kits (Start, Dvizh, Shturm, Neyro).
- **Website & Branding:**
    - **UI:** Radical minimalist "Defense Tech" design with Orbitron/Inter fonts and Glassmorphism effects.
    - **Logo:** Symmetrical tactical SVG logo (v4) with fixed aspect ratio via CSS.
    - **Localization:** 100% Russian localization, including products and AI Coach "Mikhalych".
    - **Regional Focus:** Deployment services active in Perm Krai and Udmurtia.
- **SEO:** Optimized meta-titles, descriptions, and H1-H3 hierarchy.
- **Current State:** Website fully functional and stable at [https://polygon.amanita.su](https://polygon.amanita.su).

## 6. Known Issues & Workarounds
- **Template COW:** Odoo 19 may unlink manual page-view associations during module upgrades. Fixed by hard-coding `website.page` records in XML.
- **Logo Scaling:** Fixed using `object-fit: contain` and `!important` height constraints in global assets.
