# DESIGN SYSTEM — Migii Review Bot Dashboard

**Reference:** replygenius.com Analysis dashboard
**Style:** Clean SaaS analytics — white canvas, soft cards, data-dense but breathable
**Stack:** React + Tailwind CSS + Chart.js

---

## 1. Layout

### Page Structure
```
┌──────────┬──────────────────────────────────────┐
│          │  Header (page title + settings)      │
│  Sidebar │──────────────────────────────────────│
│  (240px) │  Metric Cards Row (6 cards)          │
│          │──────────────────────────────────────│
│          │  ┌─────────────────┬────────────────┐│
│          │  │  Chart Large    │  Chart Small   ││
│          │  │  (2/3 width)    │  (1/3 width)   ││
│          │  └─────────────────┴────────────────┘│
│          │  ┌─────────────────┬────────────────┐│
│          │  │  Table          │  Table         ││
│          │  └─────────────────┴────────────────┘│
└──────────┴──────────────────────────────────────┘
```

### Grid
- **Sidebar:** Fixed 240px, collapsible to 64px (icon-only)
- **Content:** `max-w-[1200px]` centered, `px-6 py-6`
- **Card grid:** `grid grid-cols-6 gap-4` (metric cards), `grid grid-cols-3 gap-4` (charts/tables)
- **Responsive:** 
  - Desktop: sidebar + content side-by-side
  - Tablet (<1024px): sidebar overlay
  - Mobile (<768px): sidebar hidden, bottom nav

### Spacing Scale
```
4px   — xs (icon padding)
8px   — sm (intra-card spacing)
12px  — md (between label and value)
16px  — base (card padding inner elements)
20px  — lg (between sections)
24px  — xl (card padding)
32px  — 2xl (between major sections)
```

---

## 2. Colors

### Core Palette
```css
/* Background */
--bg-page:        #F9FAFB;    /* page background — very light gray */
--bg-card:        #FFFFFF;    /* card background — pure white */
--bg-sidebar:     #FFFFFF;    /* sidebar background */

/* Text */
--text-primary:   #111827;    /* headings, metric values — near black */
--text-secondary: #6B7280;    /* labels, descriptions — gray-500 */
--text-muted:     #9CA3AF;    /* vs last month, hints — gray-400 */

/* Borders */
--border-card:    #E5E7EB;    /* card borders — gray-200 */
--border-divider: #F3F4F6;    /* table dividers — gray-100 */

/* Interactive */
--primary:        #3B82F6;    /* buttons, active nav — blue-500 */
--primary-light:  #EFF6FF;    /* active nav background — blue-50 */

/* Trend Indicators */
--trend-up:       #10B981;    /* positive trend — emerald-500 */
--trend-up-bg:    #D1FAE5;    /* trend badge bg — emerald-100 */
--trend-down:     #EF4444;    /* negative trend — red-500 */
--trend-down-bg:  #FEE2E2;    /* trend badge bg — red-100 */
```

### Chart Colors (Rating Distribution — Blue Gradient)
```css
--chart-5star:    #1E40AF;    /* blue-800 — darkest */
--chart-4star:    #3B82F6;    /* blue-500 */
--chart-3star:    #60A5FA;    /* blue-400 */
--chart-2star:    #93C5FD;    /* blue-300 */
--chart-1star:    #DBEAFE;    /* blue-100 — lightest */
```

### Sentiment Gauge Colors
```css
--sentiment-negative:  #EF4444;  /* red */
--sentiment-low:       #F97316;  /* orange */
--sentiment-neutral:   #EAB308;  /* yellow */
--sentiment-good:      #22C55E;  /* green */
--sentiment-ecstatic:  #10B981;  /* emerald */
```

### Badge Colors (Scenario/Status)
```css
--badge-pending:    { bg: #FEF3C7, text: #92400E };  /* amber */
--badge-approved:   { bg: #D1FAE5, text: #065F46 };  /* green */
--badge-posted:     { bg: #DBEAFE, text: #1E40AF };  /* blue */
--badge-error:      { bg: #FEE2E2, text: #991B1B };  /* red */
--badge-skipped:    { bg: #F3F4F6, text: #6B7280 };  /* gray */
```

---

## 3. Typography

### Font Stack
```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
```

### Scale
| Element | Size | Weight | Color | Tailwind |
|---|---|---|---|---|
| Page title | 24px | 700 (bold) | text-primary | `text-2xl font-bold text-gray-900` |
| Section title (card) | 18px | 600 (semibold) | text-primary | `text-lg font-semibold text-gray-900` |
| Metric value (large) | 32px | 700 (bold) | text-primary | `text-3xl font-bold text-gray-900` |
| Metric value (medium) | 24px | 700 (bold) | text-primary | `text-2xl font-bold text-gray-900` |
| Metric label | 14px | 500 (medium) | text-secondary | `text-sm font-medium text-gray-500` |
| Trend badge | 12px | 500 (medium) | trend color | `text-xs font-medium` |
| Comparison text | 13px | 400 (normal) | text-muted | `text-[13px] text-gray-400` |
| Table header | 12px | 600 (semibold) | text-muted | `text-xs font-semibold text-gray-400 uppercase tracking-wider` |
| Table cell | 14px | 400 (normal) | text-primary | `text-sm text-gray-900` |
| Nav item | 14px | 500 (medium) | text-secondary | `text-sm font-medium text-gray-600` |
| Nav item active | 14px | 600 (semibold) | primary | `text-sm font-semibold text-blue-600` |
| Subtitle/desc | 14px | 400 (normal) | text-secondary | `text-sm text-gray-500` |

---

## 4. Components

### Metric Card
```
┌─────────────────────────────┐
│  Total ratings              │  ← label (14px gray-500)
│  316.8K   ↑ 1.4%           │  ← value (32px bold) + trend badge
│  vs last month              │  ← comparison (13px gray-400)
└─────────────────────────────┘
```
```html
<!-- Tailwind -->
<div class="bg-white rounded-lg border border-gray-200 p-5">
  <p class="text-sm font-medium text-gray-500">Total ratings</p>
  <div class="mt-2 flex items-baseline gap-2">
    <span class="text-3xl font-bold text-gray-900">316.8K</span>
    <span class="inline-flex items-center text-xs font-medium text-emerald-600 bg-emerald-50 px-1.5 py-0.5 rounded">
      ↑ 1.4%
    </span>
  </div>
  <p class="mt-1 text-[13px] text-gray-400">vs last month</p>
</div>
```

### Card Container (Charts/Tables)
```html
<div class="bg-white rounded-lg border border-gray-200 p-6">
  <div class="flex items-center justify-between mb-4">
    <div>
      <h3 class="text-lg font-semibold text-gray-900">Rating overview</h3>
      <p class="text-sm text-gray-500">How users rate your app over time.</p>
    </div>
    <!-- Time period pills -->
    <div class="flex gap-1 bg-gray-100 rounded-lg p-1">
      <button class="px-3 py-1 text-xs font-medium rounded-md text-gray-500">1 year</button>
      <button class="px-3 py-1 text-xs font-medium rounded-md bg-white text-gray-900 shadow-sm">30 days</button>
      <button class="px-3 py-1 text-xs font-medium rounded-md text-gray-500">7 days</button>
      <button class="px-3 py-1 text-xs font-medium rounded-md text-gray-500">24 hours</button>
    </div>
  </div>
  <!-- Chart area -->
</div>
```

### Sidebar Navigation
```html
<nav class="w-60 bg-white border-r border-gray-200 h-screen flex flex-col">
  <!-- Workspace selector -->
  <div class="px-4 py-4 border-b border-gray-100">
    <button class="flex items-center gap-2 text-sm font-semibold text-gray-900">
      <span class="w-6 h-6 bg-blue-500 rounded flex items-center justify-center text-white text-xs">M</span>
      My WorkSpace
    </button>
  </div>
  
  <!-- Nav items -->
  <div class="px-3 py-2">
    <a class="flex items-center gap-3 px-3 py-2 text-sm font-medium text-gray-600 rounded-lg hover:bg-gray-50">
      <icon /> Notifications
      <span class="ml-auto bg-blue-500 text-white text-xs rounded-full px-2 py-0.5">12</span>
    </a>
  </div>
  
  <!-- Section label -->
  <div class="px-6 py-2">
    <p class="text-[11px] font-semibold text-gray-400 uppercase tracking-widest">Feedback Hub</p>
  </div>
  
  <!-- Active nav item -->
  <a class="flex items-center gap-3 px-3 py-2 mx-3 text-sm font-semibold text-blue-600 bg-blue-50 rounded-lg">
    <icon /> Analysis
  </a>
  
  <!-- User profile (bottom) -->
  <div class="mt-auto px-4 py-4 border-t border-gray-100">
    <div class="flex items-center gap-3">
      <img class="w-8 h-8 rounded-full" />
      <div>
        <p class="text-sm font-medium text-gray-900">Bonnie Green</p>
        <p class="text-xs text-gray-400">[email-an]</p>
      </div>
    </div>
  </div>
</nav>
```

### Data Table
```html
<table class="w-full">
  <thead>
    <tr class="border-b border-gray-100">
      <th class="text-left text-xs font-semibold text-gray-400 uppercase tracking-wider pb-3">Metric</th>
      <th class="text-right text-xs font-semibold text-gray-400 uppercase tracking-wider pb-3">Value</th>
    </tr>
  </thead>
  <tbody>
    <tr class="border-b border-gray-50">
      <td class="py-4 text-sm text-gray-900">Users who changed rating after reply</td>
      <td class="py-4 text-sm text-gray-900 text-right font-medium">124</td>
    </tr>
  </tbody>
</table>
```

### Status Badge
```html
<span class="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-amber-50 text-amber-700">
  pending
</span>
```

### Rating Stars
```html
<div class="flex items-center gap-0.5">
  <span class="text-amber-400">★★★★</span>
  <span class="text-gray-200">★</span>
  <span class="ml-1 text-sm font-medium text-gray-900">4.0</span>
</div>
```

### Time Period Pills (Toggle Group)
```html
<div class="inline-flex bg-gray-100 rounded-lg p-1 gap-0.5">
  <button class="px-3 py-1.5 text-xs font-medium text-gray-500 rounded-md hover:text-gray-700">
    1 year
  </button>
  <button class="px-3 py-1.5 text-xs font-medium text-gray-900 bg-white rounded-md shadow-sm">
    30 days
  </button>
</div>
```

### Filter Dropdown
```html
<select class="text-sm border border-gray-200 rounded-lg px-3 py-2 text-gray-700 bg-white focus:ring-2 focus:ring-blue-500 focus:border-transparent">
  <option>All platforms</option>
  <option>Google Play</option>
  <option>App Store</option>
</select>
```

---

## 5. Charts (Chart.js Config)

### Rating Distribution (Stacked Bar)
```js
{
  type: 'bar',
  options: {
    responsive: true,
    plugins: {
      legend: {
        position: 'bottom',
        labels: { usePointStyle: true, pointStyle: 'circle', padding: 20, font: { size: 12 } }
      }
    },
    scales: {
      x: { stacked: true, grid: { display: false }, ticks: { font: { size: 11 }, color: '#9CA3AF' } },
      y: { stacked: true, grid: { color: '#F3F4F6' }, ticks: { font: { size: 11 }, color: '#9CA3AF' } }
    }
  },
  data: {
    datasets: [
      { label: '5-star', backgroundColor: '#1E40AF' },
      { label: '4-star', backgroundColor: '#3B82F6' },
      { label: '3-star', backgroundColor: '#60A5FA' },
      { label: '2-star', backgroundColor: '#93C5FD' },
      { label: '1-star', backgroundColor: '#DBEAFE' }
    ]
  }
}
```

### Sentiment Gauge (Doughnut variant)
```js
{
  type: 'doughnut',
  options: {
    circumference: 240,
    rotation: -120,
    cutout: '75%',
    plugins: { legend: { display: false } }
  },
  data: {
    datasets: [{
      data: [20, 20, 20, 20, 20],
      backgroundColor: ['#EF4444', '#F97316', '#EAB308', '#22C55E', '#10B981'],
      borderWidth: 0
    }]
  }
}
```

### Sentiment Trend (Line)
```js
{
  type: 'line',
  options: {
    responsive: true,
    tension: 0.4,
    plugins: { legend: { position: 'bottom', labels: { usePointStyle: true } } },
    scales: {
      x: { grid: { display: false } },
      y: { grid: { color: '#F3F4F6' } }
    }
  },
  data: {
    datasets: [
      { label: 'Positive', borderColor: '#10B981', backgroundColor: '#D1FAE5' },
      { label: 'Neutral', borderColor: '#6B7280', backgroundColor: '#F3F4F6' },
      { label: 'Negative', borderColor: '#EF4444', backgroundColor: '#FEE2E2' }
    ]
  }
}
```

---

## 6. Shadows & Borders

| Element | Style | Tailwind |
|---|---|---|
| Card default | 1px solid #E5E7EB, no shadow | `border border-gray-200` |
| Card hover (optional) | subtle shadow | `hover:shadow-sm transition-shadow` |
| Dropdown open | medium shadow | `shadow-lg` |
| Modal overlay | dark backdrop | `bg-black/50` |
| Active pill button | subtle shadow | `shadow-sm` |
| Sidebar | right border only | `border-r border-gray-200` |

**No heavy shadows.** Cards rely on border, not box-shadow. This keeps the clean, flat look.

---

## 7. Border Radius

| Element | Radius | Tailwind |
|---|---|---|
| Cards | 8px | `rounded-lg` |
| Buttons | 8px | `rounded-lg` |
| Badges/pills | full | `rounded-full` |
| Input fields | 8px | `rounded-lg` |
| Avatar | full | `rounded-full` |
| Time period pills (inner) | 6px | `rounded-md` |
| Time period container | 8px | `rounded-lg` |

---

## 8. Icons

Use **Lucide React** (or Heroicons Outline):
- Sidebar nav: 20px, stroke-width 1.5, `text-gray-400` (inactive), `text-blue-600` (active)
- Metric trend arrows: inline with text, same color as trend

---

## 9. Responsive Breakpoints

| Breakpoint | Layout |
|---|---|
| ≥1280px (xl) | Sidebar + 6-col metric cards + 2/3+1/3 charts |
| ≥1024px (lg) | Sidebar + 3-col metric cards + stacked charts |
| ≥768px (md) | Sidebar overlay + 2-col metric cards |
| <768px (sm) | No sidebar (bottom nav) + 1-col everything + cards stack |

---

## 10. Interaction States

| Element | Default | Hover | Active/Selected |
|---|---|---|---|
| Nav item | `text-gray-600` | `bg-gray-50` | `bg-blue-50 text-blue-600 font-semibold` |
| Button primary | `bg-blue-500 text-white` | `bg-blue-600` | `bg-blue-700` |
| Time pill | `text-gray-500` | `text-gray-700` | `bg-white text-gray-900 shadow-sm` |
| Table row | transparent | `bg-gray-50` | — |
| Card | `border-gray-200` | `border-gray-300 shadow-sm` (optional) | — |
| Filter dropdown | `border-gray-200` | `border-gray-300` | `ring-2 ring-blue-500` |

---

## 11. Animation

- **Page transitions:** none (instant navigation)
- **Loading:** skeleton placeholders with `animate-pulse` on `bg-gray-200`
- **Hover:** `transition-all duration-150` on cards, buttons
- **Charts:** Chart.js default animation (400ms ease)
- **Sidebar collapse:** `transition-[width] duration-200`
- **Toast notifications:** slide-in from top-right, `duration-300`

---

## 12. Do / Don't

### DO
- Use white cards on light gray (#F9FAFB) background
- Keep metric values large and bold (32px)
- Use blue gradient for rating charts (dark=5★, light=1★)
- Subtle trend badges with background color
- Uppercase + tracking-wider for table headers
- Breathable spacing — don't cram data

### DON'T
- No heavy drop shadows on cards
- No gradients on backgrounds or buttons
- No dark mode (v1)
- No colored card backgrounds (all white)
- No rounded corners > 8px on cards
- No icon-heavy UI — text labels always visible
- No animation on data values (no counting up)

---
## Related Documents
- [[docs/migii-review-bot/SPEC-web-app.md]] — Spec kỹ thuật web app
- [[docs/migii-review-bot/PRD-review-bot-web-app.md]] — PRD web app
