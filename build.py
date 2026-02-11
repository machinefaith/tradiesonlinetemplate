#!/usr/bin/env python3
"""
build.py — Generates a tradie website from config.json

Usage:
    python3 build.py                      # builds from ./config.json → ./dist/index.html
    python3 build.py path/to/config.json  # builds from custom config

Any AI model can automate this by:
    1. Editing config.json with the tradie's details
    2. Running: python3 build.py
    3. The site appears in ./dist/
"""

import json, sys, os, html as h

config_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'config.json')

with open(config_path) as f:
    c = json.load(f)

esc = h.escape
phone_clean = c['phone'].replace(' ', '')
areas = ' · '.join(c['areas'])
areas_meta = ', '.join(c['areas'])

services_html = '\n'.join(f'''        <div class="service-card">
          <div class="service-icon">{s['icon']}</div>
          <h3>{esc(s['title'])}</h3>
          <p>{esc(s['description'])}</p>
        </div>''' for s in c['services'])

about_html = '\n'.join(f'        <p>{esc(p)}</p>' for p in c['about_text'])
points_html = '\n'.join(f'          <li>✓ {esc(p)}</li>' for p in c['selling_points'])

reviews_html = '\n'.join(f'''        <blockquote class="review-card">
          <div class="stars">★★★★★</div>
          <p>"{esc(r['text'])}"</p>
          <cite>— {esc(r['author'])}, {esc(r['location'])}</cite>
        </blockquote>''' for r in c['reviews'])

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(c['meta_title'])}</title>
  <meta name="description" content="{esc(c['meta_description'])}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

:root {{
  --bg: #0a0f1a;
  --bg-card: #121a2b;
  --bg-card-hover: #1a2540;
  --border: #1e2d45;
  --text: #c8d0dc;
  --text-muted: #7a8599;
  --text-heading: #f0f2f5;
  --accent: {c['accent_color']};
  --accent-hover: {c['accent_hover']};
  --accent-glow: {c['accent_color']}33;
  --font: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  --radius: 8px;
  --max-w: 960px;
}}

html {{ scroll-behavior: smooth; }}
body {{
  font-family: var(--font); color: var(--text); background: var(--bg);
  line-height: 1.6; -webkit-font-smoothing: antialiased;
}}
.container {{ max-width: var(--max-w); margin: 0 auto; padding: 0 24px; }}

h1, h2, h3 {{ color: var(--text-heading); line-height: 1.2; font-weight: 700; }}
h1 {{ font-size: clamp(2.2rem, 5.5vw, 3.2rem); letter-spacing: -0.02em; }}
h2 {{ font-size: clamp(1.6rem, 3.5vw, 2.2rem); margin-bottom: 0.5rem; }}
h3 {{ font-size: 1.1rem; font-weight: 600; }}

a {{ color: var(--accent); text-decoration: none; transition: color 0.2s; }}
a:hover {{ color: var(--accent-hover); }}

.label {{
  display: inline-block; font-size: 0.7rem; font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase;
  color: var(--accent); margin-bottom: 12px;
}}

.btn {{
  display: inline-block; padding: 15px 30px; border-radius: var(--radius);
  font-weight: 700; font-size: 1rem; text-align: center;
  cursor: pointer; border: none; transition: all 0.25s;
}}
.btn:active {{ transform: scale(0.97); }}
.btn-primary {{
  background: var(--accent); color: var(--bg);
  box-shadow: 0 0 20px var(--accent-glow), 0 0 60px {c['accent_color']}15;
}}
.btn-primary:hover {{
  background: var(--accent-hover); color: var(--bg);
  box-shadow: 0 0 30px var(--accent-glow), 0 0 80px {c['accent_color']}20;
}}
.btn-secondary {{ background: transparent; color: var(--accent); border: 1.5px solid var(--accent); }}
.btn-secondary:hover {{ background: var(--accent); color: var(--bg); }}

.site-header {{
  position: sticky; top: 0; z-index: 100;
  background: rgba(10, 15, 26, 0.85);
  backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border); padding: 14px 0;
}}
.header-inner {{ display: flex; justify-content: space-between; align-items: center; }}
.logo {{ text-decoration: none; }}
.logo-name {{ display: block; font-weight: 700; font-size: 1.15rem; color: var(--text-heading); line-height: 1.2; }}
.logo-tagline {{ display: block; font-size: 0.7rem; color: var(--text-muted); letter-spacing: 0.04em; }}
.header-cta {{
  display: flex; align-items: center; gap: 8px;
  background: var(--accent); color: var(--bg);
  padding: 10px 20px; border-radius: var(--radius);
  font-weight: 700; font-size: 0.9rem; transition: all 0.25s;
  box-shadow: 0 0 15px var(--accent-glow);
}}
.header-cta:hover {{ background: var(--accent-hover); color: var(--bg); box-shadow: 0 0 25px var(--accent-glow); }}

.hero {{ padding: 80px 0 60px; }}
.highlight {{ color: var(--accent); }}
.hero-sub {{ font-size: 1.1rem; color: var(--text-muted); max-width: 540px; margin-bottom: 2rem; line-height: 1.7; }}
.hero-actions {{ display: flex; gap: 14px; flex-wrap: wrap; margin-bottom: 2.5rem; }}
.hero-image {{
  width: 100%; height: 340px; background: var(--bg-card);
  border: 1px solid var(--border); border-radius: var(--radius);
  display: flex; align-items: center; justify-content: center; overflow: hidden;
}}
.hero-image img {{ width: 100%; height: 100%; object-fit: cover; border-radius: var(--radius); }}
.photo-placeholder {{
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  text-align: center; padding: 40px 20px; color: var(--text-muted); height: 100%;
}}
.photo-placeholder span {{ font-size: 2.5rem; margin-bottom: 8px; }}
.photo-placeholder p {{ font-size: 0.85rem; line-height: 1.5; }}

.services {{ padding: 80px 0; }}
.services-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 2rem; }}
.service-card {{
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 28px 24px;
  transition: background 0.25s, border-color 0.25s;
}}
.service-card:hover {{ background: var(--bg-card-hover); border-color: var(--accent-glow); }}
.service-icon {{ font-size: 1.6rem; margin-bottom: 12px; }}
.service-card h3 {{ margin-bottom: 6px; }}
.service-card p {{ font-size: 0.9rem; color: var(--text-muted); line-height: 1.6; }}

.about {{ padding: 80px 0; border-top: 1px solid var(--border); }}
.about-inner {{ display: grid; grid-template-columns: 1fr 1.4fr; gap: 40px; align-items: start; }}
.about-photo {{
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: var(--radius); min-height: 280px;
  display: flex; align-items: center; justify-content: center; overflow: hidden;
}}
.about-photo img {{ width: 100%; height: 100%; object-fit: cover; border-radius: var(--radius); }}
.about-text p {{ color: var(--text-muted); margin-bottom: 1rem; line-height: 1.7; }}
.about-facts {{ list-style: none; margin-top: 1.2rem; }}
.about-facts li {{ padding: 7px 0; font-weight: 500; color: var(--text-heading); font-size: 0.95rem; }}

.reviews {{ padding: 80px 0; border-top: 1px solid var(--border); }}
.reviews-grid {{ display: grid; grid-template-columns: 1fr; gap: 16px; margin-top: 1.5rem; }}
.review-card {{
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 24px 28px; transition: border-color 0.25s;
}}
.review-card:hover {{ border-color: var(--accent-glow); }}
.stars {{ color: #f0b429; font-size: 0.9rem; letter-spacing: 2px; margin-bottom: 10px; }}
.review-card p {{ font-size: 0.95rem; color: var(--text); line-height: 1.6; font-style: italic; margin-bottom: 10px; }}
.review-card cite {{ font-size: 0.85rem; color: var(--text-muted); font-style: normal; }}
.reviews-note {{ margin-top: 1.5rem; font-size: 0.9rem; }}

.contact {{ padding: 80px 0; border-top: 1px solid var(--border); }}
.contact-sub {{ color: var(--text-muted); margin-bottom: 2rem; }}
.contact-inner {{ display: grid; grid-template-columns: 1fr 1fr; gap: 40px; }}
.contact-form {{ display: flex; flex-direction: column; gap: 16px; }}
.form-group {{ display: flex; flex-direction: column; gap: 6px; }}
.form-label {{ font-size: 0.9rem; font-weight: 500; color: var(--text-heading); }}
.form-select {{
  font-family: var(--font); font-size: 1rem; padding: 14px 16px;
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: var(--radius); color: var(--text-heading);
  appearance: none; -webkit-appearance: none;
  background-image: url("data:image/svg+xml;charset=US-ASCII,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%22292.4%22%20height%3D%22292.4%22%3E%3Cpath%20fill%3D%22%231FEEA3%22%20d%3D%22M287%2069.4a17.6%2017.6%200%200%200-13-5.4H18.4c-5%200-9.3%201.8-12.9%205.4A17.6%2017.6%200%200%200%200%2082.2c0%205%201.8%209.3%205.4%2012.9l128%20127.9c3.6%203.6%207.8%205.4%2012.8%205.4s9.2-1.8%2012.8-5.4L287%2095c3.5-3.5%205.4-7.8%205.4-12.8%200-5-1.9-9.2-5.5-12.8z%22%2F%3E%3C%2Fsvg%3E");
  background-repeat: no-repeat; background-position: right 16px center; background-size: 10px;
}}
.contact-form input, .contact-form textarea {{
  font-family: var(--font); font-size: 1rem; padding: 14px 16px;
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: var(--radius); color: var(--text-heading); transition: all 0.2s;
}}
.contact-form input::placeholder, .contact-form textarea::placeholder {{ color: var(--text-muted); }}
.contact-form input:focus, .contact-form textarea:focus, .form-select:focus {{
  outline: none; border-color: var(--accent);
  box-shadow: 0 0 0 2px var(--accent-glow);
}}
.contact-form .btn {{ width: 100%; }}

.contact-direct {{ display: flex; flex-direction: column; gap: 24px; padding-top: 8px; }}
.contact-label {{
  display: block; font-size: 0.7rem; color: var(--text-muted);
  text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px;
}}
.contact-value {{ font-size: 1rem; font-weight: 500; color: var(--text-heading); line-height: 1.5; }}
a.contact-value:hover {{ color: var(--accent); }}

.site-footer {{
  padding: 30px 0; border-top: 1px solid var(--border);
  text-align: center; font-size: 0.8rem; color: var(--text-muted);
}}
.footer-areas {{ margin-top: 6px; font-size: 0.75rem; color: #4a5568; }}

@media (max-width: 700px) {{
  .hero {{ padding: 50px 0 40px; }}
  .hero-image {{ height: 220px; }}
  .hero-actions {{ flex-direction: column; }}
  .hero-actions .btn {{ width: 100%; }}
  .services-grid {{ grid-template-columns: 1fr; }}
  .about-inner {{ grid-template-columns: 1fr; }}
  .about-photo {{ min-height: 200px; }}
  .contact-inner {{ grid-template-columns: 1fr; }}
  .contact-direct {{ order: -1; }}
  .header-cta span:not(.cta-icon) {{ display: none; }}
  .header-cta {{ padding: 10px 14px; }}
}}
  </style>
</head>
<body>

  <header class="site-header">
    <div class="container header-inner">
      <a href="#" class="logo">
        <span class="logo-name">{esc(c['business_name'])}</span>
        <span class="logo-tagline">{esc(c['tagline'])}</span>
      </a>
      <a href="tel:{phone_clean}" class="header-cta">
        <span class="cta-icon">📞</span>
        <span>{esc(c['phone'])}</span>
      </a>
    </div>
  </header>

  <section class="hero">
    <div class="container">
      <span class="label">{esc(c['trade'].upper())} · {esc(c['suburb'].upper())}</span>
      <h1>{c['hero_headline']}</h1>
      <p class="hero-sub">{esc(c['hero_description'])}</p>
      <div class="hero-actions">
        <a href="tel:{phone_clean}" class="btn btn-primary">Call {esc(c['owner_name'])}</a>
        <a href="#contact" class="btn btn-secondary">Get a Free Quote</a>
      </div>
    </div>
    <div class="container">
      <div class="hero-image">
        <div class="photo-placeholder">
          <span>📸</span>
          <p>Replace with a real photo from their Instagram</p>
        </div>
      </div>
    </div>
  </section>

  <section class="services" id="services">
    <div class="container">
      <span class="label">SERVICES</span>
      <h2>What {esc(c['owner_name'])} fixes</h2>
      <div class="services-grid">
{services_html}
      </div>
    </div>
  </section>

  <section class="about" id="about">
    <div class="container">
      <span class="label">ABOUT</span>
      <h2>About {esc(c['owner_name'])}</h2>
      <div class="about-inner">
        <div class="about-photo">
          <div class="photo-placeholder">
            <span>📸</span>
            <p>Photo of {esc(c['owner_name'])} / team / van</p>
          </div>
        </div>
        <div class="about-text">
{about_html}
          <ul class="about-facts">
{points_html}
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="reviews" id="reviews">
    <div class="container">
      <span class="label">REVIEWS</span>
      <h2>What people say</h2>
      <div class="reviews-grid">
{reviews_html}
      </div>
      <p class="reviews-note">
        <a href="{esc(c['google_reviews_url'])}">See more reviews on Google →</a>
      </p>
    </div>
  </section>

  <section class="contact" id="contact">
    <div class="container">
      <span class="label">CONTACT</span>
      <h2>Get a free quote</h2>
      <p class="contact-sub">Text, call, or fill in the form. {esc(c['owner_name'])} usually gets back within the hour.</p>
      <div class="contact-inner">
        <form class="contact-form" action="{esc(c['form_action'])}" method="POST">
          <!-- Smart/Qualifying Questions -->
          <div class="form-group">
            <label class="form-label">{esc(c.get('quote_questions', [{'label': 'Service needed'}])[0]['label'])}</label>
            <select name="service" class="form-select" required>
              <option value="" disabled selected>Select an option...</option>
              {''.join(f'<option value="{opt}">{opt}</option>' for opt in c.get('quote_questions', [{'options': []}])[0]['options'])}
            </select>
          </div>

           <div class="form-group">
            <label class="form-label">{esc(c.get('quote_questions', [{'label': 'Urgency'}])[1]['label'])}</label>
            <select name="urgency" class="form-select" required>
              <option value="" disabled selected>Select an option...</option>
              {''.join(f'<option value="{opt}">{opt}</option>' for opt in c.get('quote_questions', [{'options': []}])[1]['options'])}
            </select>
          </div>

          <div class="form-group">
            <label class="form-label">Your Details</label>
            <input type="text" name="name" placeholder="Your name" required>
            <input type="tel" name="phone" placeholder="Phone number" required>
            <input type="text" name="suburb" placeholder="Suburb">
          </div>
          
          <div class="form-group">
            <label class="form-label">Description</label>
            <textarea name="message" rows="3" placeholder="Describe the job briefly..."></textarea>
          </div>

          <button type="submit" class="btn btn-primary">Get Quote</button>
        </form>
        <div class="contact-direct">
          <div class="contact-method">
            <span class="contact-label">Prefer to talk?</span>
            <a href="tel:{phone_clean}" class="contact-value">{esc(c['phone'])}</a>
            <p class="contact-note">Call for emergencies (24/7)</p>
          </div>
          <div class="contact-method">
            <span class="contact-label">Email</span>
            <a href="mailto:{esc(c['email'])}" class="contact-value">{esc(c['email'])}</a>
          </div>
          <div class="contact-method">
            <span class="contact-label">Areas covered</span>
            <span class="contact-value">{esc(areas_meta)}</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <footer class="site-footer">
    <div class="container">
      <p>© 2026 {esc(c['business_name'])}. Licence #{esc(c['licence_number'])}. ABN {esc(c['abn'])}.</p>
      <p class="footer-areas">{esc(areas)}</p>
    </div>
  </footer>

</body>
</html>'''

# Write output
dist_dir = os.path.join(os.path.dirname(config_path), 'dist')
os.makedirs(dist_dir, exist_ok=True)
out_path = os.path.join(dist_dir, 'index.html')
with open(out_path, 'w') as f:
    f.write(page)

print(f'✅ Built → {out_path}')
print(f'   Open: file://{os.path.abspath(out_path)}')
