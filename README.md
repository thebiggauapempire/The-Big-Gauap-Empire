# The-Big-Gauap-Empire
To guide and lead people
/* ===== FILE: logo.svg ===== */
<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="800" height="240" viewBox="0 0 800 240">
  <rect width="100%" height="100%" fill="#000"/>
  <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle"
        font-family="Montserrat, sans-serif" font-size="36" fill="#FFD700">THE BIG GAUAP EMPIRE</text>
</svg>

<!-- ===== FILE: styles.css ===== -->
/* Big Gauap Empire - Stylesheet */
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&family=Open+Sans:wght@300;400;600&display=swap');

:root{
  --bg:#000000;
  --gold:#FFD700;
  --muted:#d9d9d9;
  --max-width:1100px;
}

*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg);color:var(--muted);font-family:'Open Sans',sans-serif}
.container{max-width:var(--max-width);margin:0 auto;padding:28px}

header.site-header{border-bottom:1px solid rgba(255,215,0,0.08);padding:18px 0;position:sticky;top:0;background:linear-gradient(180deg, rgba(0,0,0,0.92), rgba(0,0,0,0.85));z-index:50}
.header-inner{display:flex;align-items:center;justify-content:space-between;gap:12px}
.brand{display:flex;align-items:center;gap:12px}
.brand img{height:48px}
.brand h1{font-family:'Montserrat',sans-serif;color:var(--gold);margin:0;font-size:20px;letter-spacing:1px}
.nav{display:flex;gap:16px;align-items:center}
.nav a{color:var(--muted);text-decoration:none;padding:8px 10px;border-radius:6px}
.nav a.cta{background:var(--gold);color:#000;font-weight:700}
.hero{padding:60px 0;text-align:left}
.hero .eyebrow{color:var(--gold);font-weight:700;letter-spacing:1px}
.hero h2{font-family:'Montserrat',sans-serif;color:var(--gold);font-size:40px;margin:8px 0}
.hero p{max-width:700px;color:#e6e6e6}

.pillars{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:28px}
.card{background:rgba(255,255,255,0.03);padding:18px;border-radius:12px;border:1px solid rgba(255,215,0,0.06)}
.card h3{color:var(--gold);margin:0 0 8px 0}
.card p{margin:0;color:#cccbcb}

.footer{border-top:1px solid rgba(255,215,0,0.06);padding:24px 0;margin-top:40px;color:#a8a8a8;font-size:14px}

/* Utilities */
.btn{display:inline-block;padding:10px 16px;border-radius:8px;text-decoration:none}
.btn-primary{background:var(--gold);color:#000;font-weight:700}
.center{text-align:center}

/* Forms (simple) */
input,textarea,select{background:#0b0b0b;color:#fff;border:1px solid #222;padding:10px;border-radius:8px;width:100%}

/* Responsive nav */
.mobile-toggle{display:none;background:none;border:1px solid rgba(255,255,255,0.04);padding:6px;border-radius:8px;color:var(--muted)}
@media(max-width:900px){
  .nav{display:none}
  .mobile-toggle{display:inline-block}
  .hero h2{font-size:30px}
}

/* Small helpers */
.text-muted{color:#979797;font-size:14px}

/* ===== end styles.css ===== */


/* ===== FILE: script.js ===== */
// Mobile nav toggle
document.addEventListener('DOMContentLoaded', function(){
  const btn = document.getElementById('mobileToggle');
  const nav = document.getElementById('mainNav');
  if(btn){
    btn.addEventListener('click', function(){
      if(nav.style.display === 'flex') nav.style.display = 'none';
      else nav.style.display = 'flex';
    });
  }

  // Simple contact form placeholder behavior
  const contactForm = document.getElementById('contactForm');
  if(contactForm){
    contactForm.addEventListener('submit', function(e){
      e.preventDefault();
      alert('Form submitted — connect this to your email service or server to receive messages.');
      contactForm.reset();
    });
  }
});
/* ===== end script.js ===== */


/* ===== FILE: index.html ===== */
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Home - The Big Gauap Empire</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand">
      <img src="logo.svg" alt="Big Gauap Empire Logo">
      <h1>The Big Gauap Empire</h1>
    </div>
    <div>
      <button id="mobileToggle" class="mobile-toggle">Menu</button>
      <nav id="mainNav" class="nav">
        <a href="index.html">Home</a>
        <a href="about.html">About</a>
        <a href="pillars.html">Pillars</a>
        <a href="join.html">Join</a>
        <a href="media.html">Media</a>
        <a href="contact.html">Contact</a>
        <a class="cta" href="join.html">Join the Empire</a>
      </nav>
    </div>
  </div>
</header>

<main class="container">
  <section class="hero">
    <div class="eyebrow">WHERE HUSTLERS BECOME LEADERS</div>
    <h2>Welcome to The Big Gauap Empire</h2>
    <p>The Big Gauap Empire is a global network built to empower individuals through trading education, daily motivation, music, podcasts, and streaming guidance. Choose your path, learn the skills, and rise through the ranks.</p>
    <p><a class="btn btn-primary" href="join.html">Join the Empire</a></p>

    <div class="pillars" aria-label="Empire Pillars">
      <div class="card">
        <h3>Gauap Trading Academy</h3>
        <p>Learn Forex, crypto, market trends, and technical analysis. Live sessions and courses available.</p>
      </div>
      <div class="card">
        <h3>Gauap Motivation Network</h3>
        <p>Daily inspiration, mindset coaching, and accountability to keep you consistent and winning.</p>
      </div>
      <div class="card">
        <h3>Gauap Entertainment</h3>
        <p>Record label, artist development, podcasts, and events that showcase the empire's talent.</p>
      </div>
      <div class="card">
        <h3>Gauap Media & Streaming School</h3>
        <p>Master streaming setups, grow your audience, and monetize content across platforms.</p>
      </div>
    </div>
  </section>

  <section style="margin-top:28px;">
    <h3 style="color:var(--gold)">Latest from the Empire</h3>
    <p class="text-muted">Use this area to showcase recent articles, new music drops, and upcoming events. For now, link to your social channels so visitors can follow updates.</p>
  </section>

  <footer class="footer center">
    <p>© 2025 The Big Gauap Empire — Founded by Benny Light Macevele</p>
  </footer>
</main>

<script src="script.js"></script>
</body>
</html>
<!-- ===== end index.html ===== -->


/* ===== FILE: about.html ===== */
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>About - The Big Gauap Empire</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand">
      <img src="logo.svg" alt="Logo">
      <h1>The Big Gauap Empire</h1>
    </div>
    <nav class="nav">
      <a href="index.html">Home</a>
      <a href="about.html" class="active">About</a>
      <a href="pillars.html">Pillars</a>
      <a href="join.html">Join</a>
      <a href="media.html">Media</a>
      <a href="contact.html">Contact</a>
    </nav>
  </div>
</header>

<main class="container">
  <h2 style="color:var(--gold)">About The Big Gauap Empire</h2>
  <p><strong>Founder:</strong> Benny Light Macevele</p>
  <p>The Big Gauap Empire blends financial education with creative opportunity. Our mission is to empower individuals with knowledge, tools, and opportunities to create wealth, build skills and express their talents.</p>

  <section style="margin-top:18px;">
    <h3 style="color:var(--gold)">Mission</h3>
    <p>To empower individuals with the knowledge, tools, and opportunities to create wealth, build skills, and express their talents. Through trading education, daily motivation, music, podcasts, and streaming guidance, we turn hustlers into leaders.</p>

    <h3 style="color:var(--gold);margin-top:12px">Vision</h3>
    <p>To be the ultimate hub where ambition meets skill — a global network that teaches people to master financial markets, thrive in creative industries, and take control of their future, with every member playing a role.</p>
  </section>

  <footer class="footer">
    <p>© 2025 The Big Gauap Empire</p>
  </footer>
</main>

<script src="script.js"></script>
</body>
</html>
<!-- ===== end about.html ===== -->


/* ===== FILE: pillars.html ===== */
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Pillars - The Big Gauap Empire</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand">
      <img src="logo.svg" alt="Logo">
      <h1>The Big Gauap Empire</h1>
    </div>
    <nav class="nav">
      <a href="index.html">Home</a>
      <a href="about.html">About</a>
      <a href="pillars.html" class="active">Pillars</a>
      <a href="join.html">Join</a>
      <a href="media.html">Media</a>
      <a href="contact.html">Contact</a>
    </nav>
  </div>
</header>

<main class="container">
  <h2 style="color:var(--gold)">The 4 Pillars of The Big Gauap Empire</h2>

  <section class="pillars" style="margin-top:18px;">
    <div class="card">
      <h3>Gauap Trading Academy</h3>
      <p>Courses, live trading sessions, market signals, and mentorship to teach you trading from the ground up.</p>
      <p><a class="btn" href="join.html">Join Trading</a></p>
    </div>
    <div class="card">
      <h3>Gauap Motivation Network</h3>
      <p>Daily motivation, mindset coaching, success stories, and accountability programs that keep you consistent.</p>
      <p><a class="btn" href="join.html">Join Motivation</a></p>
    </div>
    <div class="card">
      <h3>Gauap Entertainment</h3>
      <p>Record label, artist development, podcast production, and events for creators and performers.</p>
      <p><a class="btn" href="join.html">Join Entertainment</a></p>
    </div>
    <div class="card">
      <h3>Gauap Media & Streaming School</h3>
      <p>Step-by-step streaming courses, equipment guides, and content growth strategies so anyone can build an audience.</p>
      <p><a class="btn" href="join.html">Join Streaming School</a></p>
    </div>
  </section>

  <footer class="footer">
    <p>© 2025 The Big Gauap Empire</p>
  </footer>
</main>

<script src="script.js"></script>
</body>
</html>
<!-- ===== end pillars.html ===== -->


/* ===== FILE: join.html ===== */
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Join - The Big Gauap Empire</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand">
      <img src="logo.svg" alt="Logo">
      <h1>The Big Gauap Empire</h1>
    </div>
    <nav class="nav">
      <a href="index.html">Home</a>
      <a href="about.html">About</a>
      <a href="pillars.html">Pillars</a>
      <a href="join.html" class="active">Join</a>
      <a href="media.html">Media</a>
      <a href="contact.html">Contact</a>
    </nav>
  </div>
</header>

<main class="container">
  <h2 style="color:var(--gold)">Join the Empire</h2>
  <p>Follow these steps to become an active member and start rising through the ranks.</p>

  <ol style="color:#ccc;line-height:1.6">
    <li>Follow the empire on social media.</li>
    <li>Join our Telegram/WhatsApp community (link below).</li>
    <li>Pick a pillar that matches your skills.</li>
    <li>Stay active, contribute, and earn promotions.</li>
  </ol>

  <section style="margin-top:18px;">
    <h3 style="color:var(--gold)">Ranks & Roles</h3>
    <ul style="color:#ccc">
      <li><strong>Recruit</strong> – New member</li>
      <li><strong>Hustler</strong> – Active in one pillar</li>
      <li><strong>Leader</strong> – Manages teams/teaches</li>
      <li><strong>Empire Elite</strong> – Core trusted members</li>
    </ul>
  </section>

  <section style="margin-top:18px;">
    <h3 style="color:var(--gold)">Quick Join Links</h3>
    <p><a class="btn" href="#" onclick="alert('Add your Telegram or WhatsApp invite link to this button')">Join Telegram</a></p>
    <p style="color:#777">Want a custom onboarding? Email <a href="mailto:contact@biggauap.com">contact@biggauap.com</a></p>
  </section>

  <footer class="footer">
    <p>© 2025 The Big Gauap Empire</p>
  </footer>
</main>

<script src="script.js"></script>
</body>
</html>
<!-- ===== end join.html ===== -->


/* ===== FILE: media.html ===== */
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Media - The Big Gauap Empire</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand">
      <img src="logo.svg" alt="Logo">
      <h1>The Big Gauap Empire</h1>
    </div>
    <nav class="nav">
      <a href="index.html">Home</a>
      <a href="about.html">About</a>
      <a href="pillars.html">Pillars</a>
      <a href="join.html">Join</a>
      <a href="media.html" class="active">Media</a>
      <a href="contact.html">Contact</a>
    </nav>
  </div>
</header>

<main class="container">
  <h2 style="color:var(--gold)">Media & Updates</h2>
  <p>Here you'll find music releases, podcast episodes, event photos, and news about The Big Gauap Empire.</p>

  <section style="margin-top:18px;">
    <h3 style="color:var(--gold)">Featured Podcast</h3>
    <p class="text-muted">Embed your podcast episodes here (Spotify, Anchor, etc.) or link to your hosting platform.</p>
  </section>

  <footer class="footer">
    <p>© 2025 The Big Gauap Empire</p>
  </footer>
</main>

<script src="script.js"></script>
</body>
</html>
<!-- ===== end media.html ===== -->


/* ===== FILE: contact.html ===== */
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Contact - The Big Gauap Empire</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="site-header">
  <div class="container header-inner">
    <div class="brand">
      <img src="logo.svg" alt="Logo">
      <h1>The Big Gauap Empire</h1>
    </div>
    <nav class="nav">
      <a href="index.html">Home</a>
      <a href="about.html">About</a>
      <a href="pillars.html">Pillars</a>
      <a href="join.html">Join</a>
      <a href="media.html">Media</a>
      <a href="contact.html" class="active">Contact</a>
    </nav>
  </div>
</header>

<main class="container">
  <h2 style="color:var(--gold)">Contact</h2>
  <p>Business Inquiries & Partnerships: <strong>Benny Light Macevele</strong></p>
  <p>Email: <a href="mailto:contact@biggauap.com">contact@biggauap.com</a></p>
  <p class="text-muted">Use the form below to send us a message (add server-side form handling or integrate with an email service).</p>

  <form id="contactForm" style="margin-top:12px;">
    <label style="display:block;color:#ccc;margin-top:12px">Your name</label>
    <input type="text" required placeholder="Your full name">
    <label style="display:block;color:#ccc;margin-top:12px">Email</label>
    <input type="email" required placeholder="you@example.com">
    <label style="display:block;color:#ccc;margin-top:12px">Message</label>
    <textarea required rows="6" placeholder="Write your message..."></textarea>
    <p><button class="btn btn-primary" type="submit">Send Message</button></p>
  </form>

  <footer class="footer">
    <p>© 2025 The Big Gauap Empire</p>
  </footer>
</main>

<script src="script.js"></script>
</body>
</html>
<!-- ===== end contact.html ===== -->
