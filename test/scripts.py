"""
Client-side interactivity for the Clean Minimal + Liquid Glass portfolio.
Runs cleanly inside Streamlit by resolving the parent document when embedded.
"""

import json


def render_script(typing_phrases: list, email_address: str, formspree_url: str) -> str:
    phrases_json = json.dumps(typing_phrases or ["AI-Powered Applications"])
    email_json = json.dumps(email_address)
    formspree_json = json.dumps(formspree_url)

    return f"""
<script>
(function() {{
  var W = (window.parent && window.parent !== window) ? window.parent : window;
  var D = W.document;
  var IO = W.IntersectionObserver || IntersectionObserver;
  var PHRASES = {phrases_json};
  var USER_EMAIL = {email_json};
  var FORMSPREE_URL = {formspree_json};

  /* Apply saved or preferred theme immediately */
  function applyTheme(theme) {{
    D.documentElement.setAttribute('data-theme', theme);
    if (D.body) D.body.setAttribute('data-theme', theme);
    try {{ W.localStorage.setItem('theme', theme); }} catch (e) {{}}
  }}

  (function syncInitialTheme() {{
    var theme = 'light';
    try {{
      theme = W.localStorage.getItem('theme') ||
        (W.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    }} catch (e) {{}}
    applyTheme(theme);
  }})();

  if (D.body) D.body.classList.add('js-ready');

  /* Modal helpers */
  function closeAllModals() {{
    var certM = D.getElementById('cert-modal');
    var certF = D.getElementById('cert-modal-iframe');
    if (certM) certM.classList.remove('open');
    if (certF) certF.src = '';
    var emailM = D.getElementById('email-modal');
    if (emailM) emailM.classList.remove('open');
    if (D.body) D.body.style.overflow = '';
  }}

  function normalizeCertUrl(url) {{
    if (!url) return '';
    url = String(url).trim();
    if (/^https?:\\/\\/github\\.com\\//i.test(url) && /\\/blob\\//i.test(url)) {{
      return url.replace('https://github.com/', 'https://raw.githubusercontent.com/').replace('/blob/', '/');
    }}
    return url;
  }}

  function init() {{
    if (D.documentElement.dataset.portfolioBound === '1') return;
    D.documentElement.dataset.portfolioBound = '1';

    /* 1. Theme Switch */
    var themeBtn = D.getElementById('theme-toggle');
    if (themeBtn) {{
      themeBtn.addEventListener('click', function() {{
        var cur = D.documentElement.getAttribute('data-theme') || 'light';
        applyTheme(cur === 'dark' ? 'light' : 'dark');
      }});
    }}

    /* 2. Hero Typing Animation */
    var typedEl = D.getElementById('hero-typing');
    if (typedEl && PHRASES.length) {{
      var pi = 0, ci = 0, deleting = false;
      function typeTick() {{
        var word = PHRASES[pi];
        if (!deleting) {{
          typedEl.textContent = word.slice(0, ++ci);
          if (ci === word.length) {{
            deleting = true;
            setTimeout(typeTick, 1900);
            return;
          }}
          setTimeout(typeTick, 62);
        }} else {{
          typedEl.textContent = word.slice(0, --ci);
          if (ci === 0) {{
            deleting = false;
            pi = (pi + 1) % PHRASES.length;
            setTimeout(typeTick, 350);
            return;
          }}
          setTimeout(typeTick, 34);
        }}
      }}
      typeTick();
    }}

    /* 3. Interactive Hero Constellation Canvas */
    var canvas = D.getElementById('hero-canvas');
    if (canvas && !W.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
      var ctx = canvas.getContext('2d');
      var hero = canvas.closest('.hero') || canvas.parentElement;
      var width = 0, height = 0, particles = [];
      var mouse = {{ x: -1000, y: -1000 }};

      function resizeCanvas() {{
        var dpr = Math.min(W.devicePixelRatio || 1, 2);
        width = hero.offsetWidth || W.innerWidth;
        height = hero.offsetHeight || 640;
        canvas.width = width * dpr;
        canvas.height = height * dpr;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }}
      resizeCanvas();
      W.addEventListener('resize', resizeCanvas);

      for (var i = 0; i < 42; i++) {{
        particles.push({{
          x: Math.random() * width,
          y: Math.random() * height,
          vx: (Math.random() - 0.5) * 0.45,
          vy: (Math.random() - 0.5) * 0.45,
          r: Math.random() * 1.8 + 1
        }});
      }}

      hero.addEventListener('mousemove', function(e) {{
        var rect = hero.getBoundingClientRect();
        mouse.x = e.clientX - rect.left;
        mouse.y = e.clientY - rect.top;
      }});
      hero.addEventListener('mouseleave', function() {{
        mouse.x = -1000; mouse.y = -1000;
      }});

      function drawMesh() {{
        ctx.clearRect(0, 0, width, height);
        var isDark = D.documentElement.getAttribute('data-theme') === 'dark';
        var dotColor = isDark ? 'rgba(96, 165, 250, 0.42)' : 'rgba(59, 130, 246, 0.28)';
        var lineColor = isDark ? 'rgba(96, 165, 250, 0.13)' : 'rgba(59, 130, 246, 0.09)';

        for (var a = 0; a < particles.length; a++) {{
          var p = particles[a];
          p.x += p.vx; p.y += p.vy;
          if (p.x < 0) p.x = width;
          if (p.x > width) p.x = 0;
          if (p.y < 0) p.y = height;
          if (p.y > height) p.y = 0;

          var dxm = mouse.x - p.x, dym = mouse.y - p.y;
          var distM = Math.sqrt(dxm * dxm + dym * dym);
          if (distM > 0 && distM < 110) {{
            p.x -= (dxm / distM) * 1.4;
            p.y -= (dym / distM) * 1.4;
          }}

          ctx.beginPath();
          ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
          ctx.fillStyle = dotColor;
          ctx.fill();

          for (var b = a + 1; b < particles.length; b++) {{
            var p2 = particles[b];
            var dx = p.x - p2.x, dy = p.y - p2.y;
            var d = Math.sqrt(dx * dx + dy * dy);
            if (d < 130) {{
              ctx.beginPath();
              ctx.strokeStyle = lineColor;
              ctx.lineWidth = 1 - d / 130;
              ctx.moveTo(p.x, p.y);
              ctx.lineTo(p2.x, p2.y);
              ctx.stroke();
            }}
          }}
        }}
        W.requestAnimationFrame(drawMesh);
      }}
      W.requestAnimationFrame(drawMesh);
    }}

    /* 4. macOS profile.json Card Window Controls */
    var card = D.querySelector('.about-creative-card');
    var restoreBtn = D.querySelector('.card-restore-btn');
    if (card) {{
      var redDot = card.querySelector('.card-dot.red');
      var yellowDot = card.querySelector('.card-dot.yellow');
      var greenDot = card.querySelector('.card-dot.green');
      if (redDot) {{
        redDot.addEventListener('click', function() {{
          card.classList.remove('minimized', 'fullscreen');
          card.classList.add('closed');
          if (restoreBtn) restoreBtn.classList.add('visible');
        }});
      }}
      if (yellowDot) {{
        yellowDot.addEventListener('click', function() {{
          card.classList.remove('fullscreen', 'closed');
          card.classList.toggle('minimized');
        }});
      }}
      if (greenDot) {{
        greenDot.addEventListener('click', function() {{
          card.classList.remove('minimized', 'closed');
          card.classList.toggle('fullscreen');
        }});
      }}
      if (restoreBtn) {{
        restoreBtn.addEventListener('click', function() {{
          card.classList.remove('closed', 'minimized', 'fullscreen');
          restoreBtn.classList.remove('visible');
        }});
      }}
    }}

    /* 5. Expandable "More Projects" Accordion & Global Click Delegation */
    D.querySelectorAll('.repo-expand-item').forEach(function(item) {{
      var toggle = item.querySelector('.repo-title-bar');
      var details = item.querySelector('.repo-expand-content');
      var expanded = item.classList.contains('expanded');
      if (toggle) toggle.setAttribute('aria-expanded', String(expanded));
      if (details) {{
        details.setAttribute('aria-hidden', String(!expanded));
        details.inert = !expanded;
      }}
    }});

    D.addEventListener('click', function(e) {{
      var repoToggle = e.target.closest('.repo-title-bar');
      if (repoToggle) {{
        var repoItem = repoToggle.closest('.repo-expand-item');
        if (repoItem) {{
          var expanded = repoItem.classList.toggle('expanded');
          repoToggle.setAttribute('aria-expanded', String(expanded));
          var repoDetails = D.getElementById(repoToggle.getAttribute('aria-controls'));
          if (repoDetails) {{
            repoDetails.setAttribute('aria-hidden', String(!expanded));
            repoDetails.inert = !expanded;
          }}
        }}
        return;
      }}

      /* Certificate modal trigger */
      var certBtn = e.target.closest('.open-cert-modal');
      if (certBtn) {{
        var m = D.getElementById('cert-modal');
        var f = D.getElementById('cert-modal-iframe');
        var t = D.getElementById('cert-modal-title');
        var l = D.getElementById('cert-modal-loading');
        if (m && f) {{
          if (t) t.textContent = certBtn.dataset.name || 'Certificate';
          if (l) l.style.display = 'flex';
          var rawUrl = normalizeCertUrl(certBtn.dataset.url);
          f.src = 'https://docs.google.com/viewer?url=' + encodeURIComponent(rawUrl) + '&embedded=true';
          m.classList.add('open');
          if (D.body) D.body.style.overflow = 'hidden';
        }}
        return;
      }}

      /* Email modal trigger */
      if (e.target.closest('#open-email-modal')) {{
        var em = D.getElementById('email-modal');
        var hint = D.getElementById('copy-email-hint');
        if (hint) hint.textContent = '';
        if (em) {{
          em.classList.add('open');
          if (D.body) D.body.style.overflow = 'hidden';
        }}
        return;
      }}

      /* Copy email button */
      if (e.target.closest('#copy-email-btn')) {{
        var hintEl = D.getElementById('copy-email-hint');
        if (W.navigator && W.navigator.clipboard) {{
          W.navigator.clipboard.writeText(USER_EMAIL).then(function() {{
            if (hintEl) hintEl.textContent = 'Copied to clipboard!';
          }});
        }}
        return;
      }}

      /* Close modals */
      if (e.target.closest('.js-close-modal') || e.target.classList.contains('modal-overlay')) {{
        closeAllModals();
        return;
      }}

      /* Mobile tab bar "More" sheet toggle */
      var moreBtn = e.target.closest('#tab-more');
      var sheet = D.getElementById('tab-sheet');
      if (moreBtn && sheet) {{
        var open = sheet.hasAttribute('hidden');
        if (open) sheet.removeAttribute('hidden'); else sheet.setAttribute('hidden', '');
        moreBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
        return;
      }}
      if (sheet && !sheet.hasAttribute('hidden') && (!e.target.closest('#tab-sheet') || e.target.closest('#tab-sheet a'))) {{
        sheet.setAttribute('hidden', '');
        var mb = D.getElementById('tab-more');
        if (mb) mb.setAttribute('aria-expanded', 'false');
      }}
    }});

    D.addEventListener('keydown', function(e) {{
      if (e.key === 'Escape') {{
        closeAllModals();
        if (card) card.classList.remove('fullscreen');
      }}
    }});

    var certIframe = D.getElementById('cert-modal-iframe');
    if (certIframe) {{
      certIframe.addEventListener('load', function() {{
        var l = D.getElementById('cert-modal-loading');
        if (l) l.style.display = 'none';
      }});
    }}

    /* 6. 3D Subtle Card Tilt (Desktop) */
    if (W.matchMedia('(hover: hover)').matches) {{
      D.querySelectorAll('.project-card, .building-card, .exp-card').forEach(function(el) {{
        el.addEventListener('mousemove', function(e) {{
          var r = el.getBoundingClientRect();
          var x = (e.clientX - r.left) / r.width - 0.5;
          var y = (e.clientY - r.top) / r.height - 0.5;
          el.style.transform = 'perspective(900px) rotateX(' + (-y * 5).toFixed(2) + 'deg) rotateY(' + (x * 5).toFixed(2) + 'deg) translateY(-6px)';
        }});
        el.addEventListener('mouseleave', function() {{
          el.style.transform = '';
        }});
      }});
    }}

    function animateHeroStats(bar) {{
      var reducedMotion = W.matchMedia &&
        W.matchMedia('(prefers-reduced-motion: reduce)').matches;
      bar.querySelectorAll('.hero-stat-num').forEach(function(el) {{
        if (el.dataset.counted === '1') return;
        var raw = el.textContent.trim();
        var match = raw.match(/^(\\d+)(.*)$/);
        if (!match) return;

        el.dataset.counted = '1';
        var target = Number(match[1]);
        var suffix = match[2];
        if (reducedMotion || target <= 0) return;

        var duration = 1300;
        var startTime = null;
        el.textContent = '0' + suffix;
        function tick(now) {{
          if (startTime === null) startTime = now;
          var progress = Math.min((now - startTime) / duration, 1);
          var eased = 1 - Math.pow(1 - progress, 3);
          el.textContent = progress === 1
            ? raw
            : String(Math.round(target * eased)) + suffix;
          if (progress < 1) W.requestAnimationFrame(tick);
        }}
        W.requestAnimationFrame(tick);
      }});
    }}

    /* 7. Scroll Reveal */
    var scrollRoot = D.querySelector('[data-testid="stAppViewContainer"]') || null;
    var revealIO = new IO(function(entries) {{
      entries.forEach(function(entry) {{
        if (entry.isIntersecting) {{
          entry.target.classList.add('revealed');
          if (entry.target.classList.contains('hero-stats-bar')) {{
            animateHeroStats(entry.target);
          }}
          revealIO.unobserve(entry.target);
        }}
      }});
    }}, {{ root: scrollRoot, threshold: 0.08 }});
    D.querySelectorAll('.reveal-item').forEach(function(el) {{ revealIO.observe(el); }});

    /* 8. Scrollspy */
    var sectionIds = ['hero', 'about', 'skills', 'experience', 'projects', 'more-projects', 'certifications', 'achievements', 'building', 'contact'];
    var navLinks = D.querySelectorAll('.nav-links a');
    var tabLinks = D.querySelectorAll('.tab-item[data-tab]');
    var scrollFrame = 0;

    function onScroll() {{
      var activeId = 'hero';
      for (var s = sectionIds.length - 1; s >= 0; s--) {{
        var sec = D.getElementById(sectionIds[s]);
        if (sec && sec.getBoundingClientRect().top <= 160) {{
          activeId = sectionIds[s];
          break;
        }}
      }}
      navLinks.forEach(function(a) {{
        a.classList.toggle('active', a.getAttribute('href') === '#' + activeId);
      }});
      tabLinks.forEach(function(t) {{
        t.classList.toggle('active', t.dataset.tab === activeId);
      }});
    }}
    function scheduleScrollUpdate() {{
      if (scrollFrame) return;
      scrollFrame = W.requestAnimationFrame(function() {{
        scrollFrame = 0;
        onScroll();
      }});
    }}
    D.addEventListener('scroll', scheduleScrollUpdate, {{ passive: true, capture: true }});
    W.addEventListener('scroll', scheduleScrollUpdate, {{ passive: true }});
    W.addEventListener('resize', scheduleScrollUpdate, {{ passive: true }});
    onScroll();

    /* 9. AJAX Quick Contact Form (Formspree) */
    var form = D.getElementById('contact-form');
    if (form) {{
      form.addEventListener('submit', function(e) {{
        e.preventDefault();
        var btn = form.querySelector('.btn-submit');
        var status = D.getElementById('form-status');
        var label = btn ? btn.querySelector('.btn-content') : null;
        var payload = {{
          name: (D.getElementById('cf-name') || {{}}).value || '',
          email: (D.getElementById('cf-email') || {{}}).value || '',
          subject: (D.getElementById('cf-subject') || {{}}).value || 'Portfolio Inquiry',
          message: (D.getElementById('cf-message') || {{}}).value || ''
        }};
        if (btn) btn.disabled = true;
        if (label) label.textContent = 'Sending...';

        fetch(FORMSPREE_URL, {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json', 'Accept': 'application/json' }},
          body: JSON.stringify(payload)
        }}).then(function(res) {{
          if (res.ok) {{
            form.reset();
            if (btn) btn.classList.add('sent');
            if (label) label.textContent = 'Message Sent!';
            if (status) {{
              status.className = 'form-status success';
              status.textContent = 'Thanks for reaching out — I will get back to you within 24 hours.';
            }}
          }} else {{
            throw new Error('Submission failed');
          }}
        }}).catch(function() {{
          if (label) label.textContent = 'Send Message';
          if (status) {{
            status.className = 'form-status error';
            status.textContent = 'Could not send right now. Please try emailing directly via the Email button above.';
          }}
        }}).finally(function() {{
          setTimeout(function() {{
            if (btn) {{ btn.disabled = false; btn.classList.remove('sent'); }}
            if (label) label.textContent = 'Send Message';
          }}, 4000);
        }});
      }});
    }}
  }}

  if (D.readyState === 'complete') {{
    setTimeout(init, 120);
  }} else {{
    W.addEventListener('load', function() {{ setTimeout(init, 120); }});
    setTimeout(init, 500);
  }}
}})();
</script>
"""
