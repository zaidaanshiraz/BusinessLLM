# Corporate Color Palette & Typography Guide

## 🎨 Color Palette

### Primary Colors

| Element | Hex Code | Usage | Example |
|---------|----------|-------|---------|
| **Primary** | `#0A3D62` | Navbar, Primary Buttons, Main Headings | Deep Navy Blue |
| **Secondary** | `#3C6382` | Tabs, Highlights, Sidebar Titles | Medium Steel Blue |
| **Accent** | `#82CCDD` | Icons, Section Borders, Tonal Backgrounds | Soft Cyan |

### Functional Colors

| Element | Hex Code | Usage | Example |
|---------|----------|-------|---------|
| **Success (Finance)** | `#1DD1A1` | Positive Metrics, ROI Results, Success Messages | Bright Mint |
| **Warning (Risk)** | `#FFC312` | Operations Risks, Attention Alerts | Golden Yellow |

### Background & Text

| Element | Hex Code | Usage | Example |
|---------|----------|-------|---------|
| **Light Background** | `#F8F9FA` | Main Content Background (Light Mode) | Off-White |
| **Text Primary** | `#1E272E` | Body Text, Main Content (Light Mode) | Charcoal |
| **Dark BG** | `#0d1117` | Main Background (Dark Mode) | Deep Slate |
| **Dark Text** | `#c9d1d9` | Text Color (Dark Mode) | Cool Gray |

---

## 🔤 Typography

### Font Families

| Role | Font | Weight | Usage |
|------|------|--------|-------|
| **Headings** | Poppins | Bold (700) | H1, H2, H3, Titles |
| **Body Text** | Inter | Regular (400) | Paragraphs, Descriptions |
| **Small/Technical** | Inter | Medium (500) | Labels, Captions, Metrics |
| **Buttons** | Poppins | Bold (700) | CTAs, Primary Actions |

### Font Usage Examples

```css
/* Headings */
h1, h2, h3 {
  font-family: 'Poppins', sans-serif;
  font-weight: 700;
  color: #0A3D62;
}

/* Body Text */
p, div, span {
  font-family: 'Inter', sans-serif;
  font-weight: 400;
  color: #1E272E;
}

/* Small Text / Labels */
.small-text, label {
  font-family: 'Inter', sans-serif;
  font-weight: 500;
  font-size: 0.875rem;
}
```

---

## 🎯 Component Color Mapping

### Navigation & Structure

- **Sidebar Background (Light)**: Linear gradient `#F8F9FA` → `#ffffff`
- **Sidebar Background (Dark)**: Linear gradient `#161b22` → `#0d1117`
- **Sidebar Border**: `#82CCDD` (Accent) - 3px solid
- **Header Gradient**: `#0A3D62` → `#3C6382`

### Interactive Elements

#### Buttons
- **Primary Button**: Gradient `#0A3D62` → `#3C6382`
- **Hover State**: Gradient `#3C6382` → `#82CCDD`
- **Shadow**: `0 6px 20px rgba(10,61,98,0.4)`

#### Inputs & Forms
- **Border (Default)**: `#e2e8f0`
- **Border (Focus)**: `#82CCDD` (Accent)
- **Focus Shadow**: `0 0 0 3px rgba(130,204,221,0.2)`

#### Tabs
- **Background**: Cards with `#ffffff` background
- **Active Tab**: `#3C6382` (Secondary) with white text
- **Hover Border**: `#3C6382`
- **Active Shadow**: `0 4px 12px rgba(10,61,98,0.3)`

### Content Cards

#### Stats Dashboard
- **Card Background (Light)**: `#ffffff`
- **Card Background (Dark)**: `#1c2128`
- **Border**: `2px solid #e2e8f0` (Light) / `#30363d` (Dark)
- **Number Colors**: Uses gradient of respective metric color

| Metric | Color | Meaning |
|--------|-------|---------|
| AI Agents | `#0A3D62` | Primary |
| Documents | `#3C6382` | Secondary |
| Conversations | `#82CCDD` | Accent |
| Privacy | `#1DD1A1` | Success |

#### Agent Cards
| Agent | Gradient Start | Gradient End |
|-------|---------------|--------------|
| Research | `#0A3D62` | `#3C6382` |
| Finance | `#1DD1A1` | `#3C6382` |
| Marketing | `#82CCDD` | `#3C6382` |
| Operations | `#FFC312` | `#82CCDD` |
| CEO | `#0A3D62` | `#82CCDD` |

### Message Bubbles

- **User Border**: `#82CCDD` (Accent) - 5px left border
- **Assistant Border**: `#0A3D62` (Primary) - 5px left border
- **Background (Light)**: `#ffffff`
- **Background (Dark)**: `#1c2128`

### Alerts & Notifications

- **Success**: Left border `#1DD1A1`, Background tint `rgba(29,209,161,0.05)`
- **Warning**: Left border `#FFC312`, Background tint `rgba(255,195,18,0.05)`
- **Border Width**: 5px left border

### Progress & Loaders

- **Progress Bar**: Linear gradient `#0A3D62` → `#3C6382` → `#82CCDD`
- **Loading Spinner**: Primary color `#0A3D62`

---

## 🌓 Dark Mode Variations

### Color Adjustments for Dark Theme

| Element | Light Mode | Dark Mode |
|---------|-----------|-----------|
| Primary Gradient Start | `#0A3D62` | `#3C6382` |
| Primary Gradient End | `#3C6382` | `#82CCDD` |
| Background | `#F8F9FA` | `#0d1117` |
| Card Background | `#ffffff` | `#1c2128` |
| Text Color | `#1E272E` | `#c9d1d9` |
| Secondary Text | `#4a5568` | `#8b949e` |
| Border Color | `#e2e8f0` | `#30363d` |

---

## 📝 Implementation Notes

### Google Fonts Import
```css
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&family=Inter:wght@400;500;600&display=swap');
```

### CSS Variables Structure
```css
:root {
  /* Corporate Colors */
  --primary: #0A3D62;
  --secondary: #3C6382;
  --accent: #82CCDD;
  --success: #1DD1A1;
  --warning: #FFC312;
  --light-bg: #F8F9FA;
  --text-primary: #1E272E;
  
  /* Theme-based (dynamic) */
  --bg-primary: /* switches based on theme */
  --card-bg: /* switches based on theme */
  --text-color: /* switches based on theme */
}
```

### Accessibility Considerations

- **Contrast Ratios**: All text colors meet WCAG AA standards (4.5:1 minimum)
- **Focus States**: Clear 3px accent-colored rings on all interactive elements
- **Hover Effects**: Smooth transitions (0.3s) for better visual feedback
- **Color Blindness**: Success and warning use both color AND iconography

---

## 🚀 Files Updated

1. **`src/app/app_enterprise.py`**
   - Updated CSS variables with new corporate colors
   - Added Google Fonts import (Poppins + Inter)
   - Updated all button, tab, input, and card styling
   - Enhanced dark mode color variations

2. **`src/app/ui_components.py`**
   - Updated logo header gradient
   - Updated stats dashboard colors
   - Updated agent card gradients
   - Updated message bubble borders
   - Updated welcome message styling
   - Added font families to all components

3. **`.streamlit/config.toml`**
   - Updated `primaryColor` to `#0A3D62`
   - Updated `backgroundColor` to `#F8F9FA`
   - Updated `textColor` to `#1E272E`

---

## 🎨 Brand Identity

This color palette creates a **professional, trustworthy, and modern** brand identity suitable for enterprise business applications:

- **Navy Blues (#0A3D62, #3C6382)**: Convey trust, stability, and professionalism
- **Cyan Accent (#82CCDD)**: Adds innovation and modern tech feel
- **Success Green (#1DD1A1)**: Positive financial outcomes and success
- **Warning Yellow (#FFC312)**: Draws attention without being alarming
- **Poppins Font**: Modern, geometric, professional headlines
- **Inter Font**: Clean, highly readable body text

Perfect for B2B, fintech, consulting, and enterprise SaaS applications.
