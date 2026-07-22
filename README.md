# Excellence Academy — Premium Apple-Style Scrollytelling School Website

A world-class, premium school website built with **Python Flask**, **HTML5 Canvas**, and **GSAP ScrollTrigger**. Featuring Apple.com / Sony product-launch style scrollytelling image sequence animations, elegant typography, glassmorphism design, and zero hardcoded frame counts.

---

## Features

- **Apple/Sony Style Scrollytelling**: Sticky 100vh canvas rendering frame-by-frame motion sequences with zero jerk or lag.
- **Dynamic Image Frame Auto-Detection**: Flask scans sequence folders at runtime and naturally sorts frame files (`ezgif-frame-001.jpg` ... `160`). No hardcoding frame counts anywhere.
- **One-Line Folder Config**: Adding, removing, or reordering sequence sections (e.g., adding a `classroom` folder) requires updating a single Python dictionary entry in `app.py`.
- **Preloader & Smart Preload**: Percentage-based loading screen (`Loading Experience... XX%`) preloads initial sequence images before enabling scroll, and lazily preloads subsequent sections in the background.
- **Synchronized Overlays & Color Shifts**: Side floating glassmorphism cards and background gradient shifts adapt dynamically as the user scrolls across sections (`Campus` → `Canteen` → `Sports` → `Auditorium`).
- **Comprehensive Sections**: Hero Section, Interactive Academics, Admissions Timeline, Faculty Showcase, Testimonials, Photo Gallery, AJAX Contact Form, and Footer.

---

## Folder Structure

```
school-website/
│
├── app.py                   # Flask backend with APIs & SEQUENCE_FOLDERS config
├── requirements.txt         # Python dependencies
├── static/
│   ├── css/
│   │   └── style.css        # CSS custom properties, Apple light theme system
│   ├── js/
│   │   └── main.js         # GSAP ScrollTrigger scrollytelling & canvas engine
│   └── images/
│       ├── school/          # Campus frame images (001.jpg .. 160.jpg)
│       ├── canteen/         # Canteen frame images (001.jpg .. 141.jpg)
│       ├── sports/          # Sports Hall frame images (001.jpg .. 160.jpg)
│       └── auditorium/      # Auditorium frame images (001.jpg .. 160.jpg)
├── templates/
│   ├── base.html            # Layout template, header, preloader, footer
│   └── index.html           # Main home page with scrollytelling & sections
└── README.md
```

---

## Quick Start (Run Locally)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Launch Flask Application
```bash
python app.py
```
*or using Flask CLI:*
```bash
flask run --port=5000
```

### 3. Open in Browser
Visit `http://localhost:5000` or `http://127.0.0.1:5000` in your web browser.

---

## How to Add a New Image Sequence Folder (e.g. `classroom`)

Adding a new section is a **ONE-LINE configuration change** in `app.py`:

1. Place your frame images inside `static/images/classroom/` (e.g. `ezgif-frame-001.jpg`, `ezgif-frame-002.jpg`...).
2. Open `app.py` and append your section dictionary to `SEQUENCE_FOLDERS`:

```python
SEQUENCE_FOLDERS = [
    {"key": "school", "title": "Our Campus", "folder": "school", ...},
    {"key": "canteen", "title": "Dining & Nutrition", "folder": "canteen", ...},
    {"key": "sports", "title": "Sports Complex", "folder": "sports", ...},
    {"key": "auditorium", "title": "Auditorium & Arts", "folder": "auditorium", ...},
    # ADD NEW FOLDER HERE:
    {
        "key": "classroom",
        "title": "Smart Classrooms",
        "tagline": "Interactive Learning Spaces",
        "folder": "classroom",
        "description": "Ergonomic 4K collaborative learning suites designed for project-based inquiry.",
        "stats": [
            {"value": "1:8", "label": "Teacher Ratio"},
            {"value": "4K", "label": "Touch Displays"},
            {"value": "100%", "label": "Ergonomic"}
        ],
        "cta": "Explore Classrooms"
    }
]
```

The Flask API `/api/frames/classroom` will automatically detect the number of frames, sort them, and update the UI and scrollytelling sequence with zero additional code changes!

---

## How to Customize Colors & Fonts

All design tokens are defined in `static/css/style.css` under `:root`:

- **Primary Background**: `--bg-main` (default: `#FBFBF9` warm off-white)
- **Primary Accent**: `--accent-primary` (default: `#0A192F` deep royal navy)
- **Secondary Accent**: `--accent-secondary` (default: `#D97706` warm terracotta)
- **Headings Font**: `--font-heading` (default: `'Playfair Display', serif`)
- **Body Font**: `--font-body` (default: `'Plus Jakarta Sans', sans-serif`)

---

## Performance Optimization Recommendation (WebP Conversion)

Currently, the frame sequences contain high-resolution JPEG images totaling ~600 frames. For production hosting and super-fast bandwidth loading, it is recommended to convert these images to **WebP format**:

Using Python or ImageMagick/cwebp:
```bash
# Example python batch conversion script snippet:
from PIL import Image
import glob

for img_path in glob.glob('static/images/*/*.jpg'):
    im = Image.open(img_path)
    im.save(img_path.replace('.jpg', '.webp'), 'webp', quality=82)
```
The Flask backend auto-detects `.webp` files alongside `.jpg` files automatically.
