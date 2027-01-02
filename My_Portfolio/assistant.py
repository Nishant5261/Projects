"""
Interactive terminal assistant ("ask-nishant — an AI that only knows this site").
Builds a live knowledge payload from portfolio_data.json + live GitHub projects
and certificates. Works immediately via a built-in site-grounded responder, and
optionally proxies to an external LLM endpoint when LINKS["assistant_url"] is set.
"""

import html as _html
import json


def render_assistant_css() -> str:
    return """
<style>
.ask-term {
    --term-bg: #1E1E2E; --term-bar: #181825; --term-text: #CDD6F4;
    --term-dim: #7F849C; --term-green: #79DCAA; --term-yellow: #F9E2AF;
    --term-purple: #C3A6FF; --term-blue: #89B4FA; --term-red: #F38BA8;
    position: fixed; right: 1.5rem; bottom: 5.25rem; z-index: 10001;
    display: flex; flex-direction: column; width: min(420px, calc(100vw - 2rem));
    height: min(34rem, calc(100vh - 7rem)); max-height: calc(100vh - 7rem);
    margin: 0; border-radius: 1rem; overflow: hidden;
    background: var(--term-bg); border: 1px solid rgba(255, 255, 255, 0.09);
    box-shadow: 0 30px 60px -20px rgba(0, 0, 0, 0.45), 0 0 0 1px rgba(0, 0, 0, 0.04);
    font-family: 'Fira Code', monospace !important; font-size: 0.86rem;
    line-height: 1.65; color: var(--term-text); text-align: left;
    opacity: 0; visibility: hidden; pointer-events: none;
    transform: translateY(12px) scale(0.98); transform-origin: bottom right;
    transition: opacity 0.2s ease, transform 0.2s ease, visibility 0s linear 0.2s;
    transition-delay: 0s, 0s, 0.2s;
}
.ask-term.is-open {
    opacity: 1; visibility: visible; pointer-events: auto; transform: none;
    transition-delay: 0s;
}
.ask-launcher {
    position: fixed; right: 1.5rem; bottom: 1.5rem; z-index: 10002;
    display: inline-flex; align-items: center; justify-content: center; gap: 0.6rem;
    padding: 0.8rem 1.05rem; border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 999px; background: linear-gradient(135deg, #3B82F6, #2563EB);
    color: #fff; font-family: var(--font-primary, sans-serif); font-size: 0.95rem;
    font-weight: 600; cursor: pointer; box-shadow: 0 8px 24px rgba(37, 99, 235, 0.32);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.ask-launcher:hover { transform: translateY(-3px); box-shadow: 0 12px 28px rgba(37, 99, 235, 0.4); }
.ask-launcher:focus-visible, .term-close:focus-visible {
    outline: 3px solid #93C5FD; outline-offset: 3px;
}
.ask-launcher svg { width: 20px; height: 20px; flex-shrink: 0; }
.term-close {
    flex-shrink: 0; width: 28px; height: 28px; padding: 0; border: 1px solid rgba(205, 214, 244, 0.18);
    border-radius: 7px; background: transparent; color: var(--term-dim); font-size: 1.15rem;
    line-height: 1; cursor: pointer; transition: color 0.15s ease, border-color 0.15s ease;
}
.term-close:hover { color: var(--term-text); border-color: rgba(205, 214, 244, 0.45); }
.ask-term.is-open .term-body {
    flex: 1; min-height: 0; max-height: none; scrollbar-gutter: stable;
}
[data-theme="dark"] .ask-term {
    --term-bg: #121214; --term-bar: #0D0D0F; border-color: rgba(255, 255, 255, 0.08);
    box-shadow: 0 40px 80px -20px rgba(0, 0, 0, 0.72), 0 0 0 1px rgba(255, 255, 255, 0.03);
}
.term-bar {
    display: flex; align-items: center; gap: 0.65rem; padding: 0.75rem 1rem;
    background: var(--term-bar); border-bottom: 1px solid rgba(255, 255, 255, 0.07);
    user-select: none;
}
.term-title {
    flex: 1; min-width: 0; margin: 0; font-family: 'Fira Code', monospace !important;
    font-size: 0.78rem !important; line-height: 1.4; font-weight: 600; color: var(--term-text);
    white-space: normal; overflow-wrap: anywhere; text-align: center;
}
.term-title span { font-weight: 400; color: var(--term-dim); }
.term-status { display: inline-flex; align-items: center; gap: 0.42rem; flex-shrink: 0; font-size: 0.74rem; color: var(--term-dim); }
.term-status i { display: block; width: 7px; height: 7px; border-radius: 50%; background: var(--term-green); box-shadow: 0 0 9px var(--term-green); }
.term-status[data-state="busy"] i { background: var(--term-yellow); box-shadow: 0 0 9px var(--term-yellow); animation: termPulse 0.9s ease-in-out infinite; }
.term-status[data-state="wait"] i { background: var(--term-red); box-shadow: 0 0 9px var(--term-red); }
@keyframes termPulse { 50% { opacity: 0.35; } }
.term-body {
    display: flex; flex-direction: column; gap: 0.5rem; min-height: 11.5rem; max-height: 22rem;
    padding: 1.15rem 1.35rem 0.65rem; overflow-y: auto; overscroll-behavior: contain;
    scrollbar-width: thin; scrollbar-color: rgba(205, 214, 244, 0.18) transparent;
}
.term-body::-webkit-scrollbar { width: 6px; }
.term-body::-webkit-scrollbar-track { background: transparent; }
.term-body::-webkit-scrollbar-thumb { background: rgba(205, 214, 244, 0.18); border-radius: 3px; }
.term-comment { margin: 0; color: var(--term-dim); }
.term-comment[hidden], .term-suggest[hidden] { display: none; }
.term-suggest { display: flex; flex-direction: column; align-items: flex-start; gap: 0.2rem; margin: 0.15rem 0 0.35rem; }
.term-suggest button {
    padding: 0.15rem 0.45rem; margin-left: -0.45rem; border: 0; border-radius: 4px;
    background: transparent; color: var(--term-yellow); font-family: 'Fira Code', monospace !important;
    font-size: 0.86rem; text-align: left; cursor: pointer; transition: background 0.15s ease;
}
.term-suggest button::before { content: '\\276F  '; color: var(--term-green); }
.term-suggest button:hover, .term-suggest button:focus-visible { background: rgba(249, 226, 175, 0.09); outline: none; }
.term-q { color: var(--term-yellow); overflow-wrap: anywhere; margin-top: 0.35rem; }
.term-q-sign { color: var(--term-green); }
.term-a {
    padding-left: 1.1rem; border-left: 1px solid rgba(205, 214, 244, 0.14);
    white-space: pre-line; overflow-wrap: anywhere; color: var(--term-text);
}
.term-a.is-error { color: var(--term-red); }
.term-a a { color: var(--term-blue) !important; text-decoration: underline !important; text-underline-offset: 3px; }
.term-a strong { color: var(--term-green); font-weight: 600; }
.term-spin { color: var(--term-purple); }
.term-caret { display: inline-block; width: 0.55em; height: 1.05em; margin-left: 2px; vertical-align: -0.15em; background: var(--term-green); }
.term-cmd {
    display: block; margin-top: 0.45rem; padding: 0; border: 0; background: none;
    color: var(--term-purple); font-family: 'Fira Code', monospace !important;
    font-size: 0.82rem; cursor: pointer; text-align: left;
}
.term-cmd:hover { color: #E0D4FF; text-decoration: underline; text-underline-offset: 3px; }
.term-input { display: flex; align-items: center; gap: 0.65rem; padding: 0.85rem 1.35rem 1.15rem; }
.term-prompt { flex-shrink: 0; white-space: nowrap; user-select: none; font-size: 0.86rem; margin: 0; }
.tp-user { color: var(--term-green); }
.tp-path { color: var(--term-blue); }
.tp-dim { color: var(--term-dim); }
.term-input input {
    flex: 1; min-width: 0; padding: 0; border: 0; background: transparent;
    color: var(--term-text); font-family: 'Fira Code', monospace !important;
    font-size: 0.86rem; caret-color: var(--term-green); outline: none;
}
.term-input input::placeholder { color: var(--term-dim); opacity: 0.72; }
.term-enter {
    flex-shrink: 0; width: 34px; height: 34px; border: 1px solid rgba(205, 214, 244, 0.16);
    border-radius: 8px; background: transparent; color: var(--term-dim);
    font-family: 'Fira Code', monospace !important; font-size: 1rem; cursor: pointer;
    display: inline-flex; align-items: center; justify-content: center; transition: all 0.15s ease;
}
.term-enter:hover, .term-enter:focus-visible {
    color: var(--term-text); border-color: rgba(205, 214, 244, 0.42);
    background: rgba(255, 255, 255, 0.04); outline: none;
}
.term-input.is-busy input, .term-input.is-busy .term-enter { opacity: 0.5; pointer-events: none; }
@media (max-width: 640px) {
    .ask-launcher {
        right: 0.85rem; bottom: calc(5.25rem + env(safe-area-inset-bottom));
        padding: 0.75rem 0.95rem;
    }
    .ask-term {
        right: 0.75rem; bottom: calc(9.5rem + env(safe-area-inset-bottom));
        width: calc(100vw - 1.5rem); height: min(34rem, calc(100vh - 12rem));
        max-height: calc(100vh - 12rem); font-size: 0.78rem;
        height: min(34rem, calc(100dvh - 12rem)); max-height: calc(100dvh - 12rem);
    }
    .term-bar { gap: 0.5rem; padding: 0.65rem 0.8rem; }
    .term-title { font-size: 0.68rem !important; text-align: left; }
    .term-title span { display: block; }
    .term-body { min-height: 0; padding: 0.9rem 1rem 0.5rem; }
    .term-input { padding: 0.7rem 1rem 0.9rem; gap: 0.45rem; }
}
@media (prefers-reduced-motion: reduce) {
    .ask-term, .ask-launcher, .term-close { transition: none; }
}
</style>
"""


def render_assistant_html(handle: str = "nishant", suggestions=None) -> str:
    safe_handle = _html.escape(handle)
    prompts = suggestions or [
        "what did he build at bharat work?",
        "tell me about his live projects",
        "what skills and certifications does he have?",
    ]
    suggest_btns = "".join(
        f'<button type="button">{_html.escape(q)}</button>' for q in prompts
    )
    return f"""
<button type="button" class="ask-launcher" id="ask-launcher" aria-label="Open Ask Nishant chat" aria-controls="ask-card" aria-expanded="false">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8v.5z"/>
    <path d="M8 11h8M8 14h5"/>
  </svg>
  <span>Ask Nishant</span>
</button>
<div class="ask-term" id="ask-card" role="dialog" aria-modal="false" aria-labelledby="ask-title" aria-hidden="true">
  <div class="term-bar">
    <div class="term-title" id="ask-title" role="heading" aria-level="3">ask-{safe_handle} <span>&mdash; an AI that only knows this site</span></div>
    <span class="term-status" id="ask-status"><i aria-hidden="true"></i>online</span>
    <button type="button" class="term-close" id="ask-close" aria-label="Close Ask Nishant chat">&times;</button>
  </div>
  <div class="term-body" id="ask-log" aria-live="polite">
    <p class="term-comment"># Ask anything about my work. Answers come from this page, so they can be imperfect.</p>
    <p class="term-comment" id="ask-try-label"># Try one:</p>
    <div class="term-suggest" id="ask-suggestions">
      {suggest_btns}
    </div>
  </div>
  <form class="term-input" id="ask-form">
    <label for="ask-input" class="term-prompt">
      <span class="tp-user">{safe_handle}@portfolio</span><span class="tp-dim">:</span><span class="tp-path">~</span><span class="tp-dim">$</span>
    </label>
    <input id="ask-input" type="text" maxlength="300" autocomplete="off" spellcheck="false" placeholder="type a question..." />
    <button type="submit" class="term-enter" aria-label="Send question">&#8629;</button>
  </form>
</div>
"""


def _build_knowledge_payload(data: dict, projects: list, certs: list, links: dict) -> dict:
    """Compact site-grounded payload passed to the terminal engine."""
    skills = {}
    for cat, items in (data.get("skills") or {}).items():
        if isinstance(items, list):
            skills[cat] = [it.get("name", "") for it in items if it.get("name")]

    return {
        "profile": data.get("profile", {}),
        "education": data.get("education", []),
        "experience": data.get("experience", []),
        "achievements": data.get("achievements", []),
        "building": data.get("building", []),
        "skills": skills,
        "projects": [
            {
                "title": p.get("title", ""),
                "role": p.get("role", ""),
                "desc": p.get("desc", ""),
                "tech": p.get("tech", []),
                "preview": p.get("preview", ""),
                "source": p.get("source", ""),
                "has_live": bool(p.get("has_live")),
            }
            for p in (projects or [])
        ],
        "certs": [
            {
                "name": c.get("name", ""),
                "issuer": c.get("issuer", ""),
                "status": c.get("status", "Certified"),
                "link": c.get("link", ""),
            }
            for c in (certs or [])
        ],
        "links": {
            "github": links.get("github", ""),
            "linkedin": links.get("linkedin", ""),
            "resume": links.get("resume", ""),
            "email": links.get("email", ""),
        },
        "endpoint": links.get("assistant_url", "").strip(),
    }


def render_assistant_script(data: dict, projects: list, certs: list, links: dict) -> str:
    payload = _build_knowledge_payload(data, projects, certs, links)
    kb_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    return f"""
<script>
(function() {{
  var W = (window.parent && window.parent !== window) ? window.parent : window;
  var D = W.document;
  var KB = {kb_json};

  function initAskTerminal() {{
    var card = D.getElementById('ask-card');
    var launcher = D.getElementById('ask-launcher');
    var closeButton = D.getElementById('ask-close');
    if (!card || card.dataset.bound === '1') return;
    card.dataset.bound = '1';

    var log = D.getElementById('ask-log');
    var form = D.getElementById('ask-form');
    var input = D.getElementById('ask-input');
    var suggestions = D.getElementById('ask-suggestions');
    var tryLabel = D.getElementById('ask-try-label');
    var status = D.getElementById('ask-status');
    var reducedMotion = W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var history = [];
    var busy = false;
    var firstName = ((KB.profile && KB.profile.name) || 'Nishant').split(' ')[0];

    function setStatus(text, state) {{
      if (!status) return;
      status.lastChild.textContent = text;
      status.dataset.state = state || '';
    }}

    function setOpen(open, restoreFocus) {{
      if (!open && launcher && (restoreFocus || card.contains(D.activeElement))) {{
        launcher.focus({{ preventScroll: true }});
      }}
      card.classList.toggle('is-open', open);
      card.setAttribute('aria-hidden', String(!open));
      if (launcher) {{
        launcher.setAttribute('aria-expanded', String(open));
        launcher.setAttribute('aria-label', open ? 'Close Ask Nishant chat' : 'Open Ask Nishant chat');
      }}
      if (open && input) input.focus({{ preventScroll: true }});
    }}

    if (launcher) {{
      launcher.addEventListener('click', function() {{
        var open = !card.classList.contains('is-open');
        setOpen(open, !open);
      }});
    }}
    if (closeButton) {{
      closeButton.addEventListener('click', function() {{ setOpen(false, true); }});
    }}
    D.addEventListener('keydown', function(e) {{
      if (e.key === 'Escape' && card.classList.contains('is-open')) setOpen(false, true);
    }});
    D.addEventListener('click', function(e) {{
      if (card.classList.contains('is-open') && !card.contains(e.target) &&
          (!launcher || !launcher.contains(e.target))) setOpen(false, false);
    }});

    function scrollDown() {{
      if (log) log.scrollTop = log.scrollHeight;
    }}

    function linkified(text) {{
      var frag = D.createDocumentFragment();
      var pattern = /(https?:\\/\\/[^\\s<>"]+[^\\s<>".,;:!?)\\]]|[\\w.+-]+@[\\w-]+\\.[\\w.-]*\\w)/g;
      var last = 0, match;
      while ((match = pattern.exec(text)) !== null) {{
        frag.append(text.slice(last, match.index));
        var a = D.createElement('a');
        var raw = match[0];
        var isEmail = raw.indexOf('http') !== 0;
        a.href = isEmail ? ('mailto:' + raw) : raw;
        if (!isEmail) {{ a.target = '_blank'; a.rel = 'noopener noreferrer'; }}
        var shortText = raw.replace(/^https?:\\/\\/(www\\.)?/, '').replace(/[?#].*$/, '').replace(/\\/$/, '');
        a.textContent = (isEmail || shortText.length <= 38) ? (isEmail ? raw : shortText) : (shortText.slice(0, 35) + '…');
        if (!isEmail) a.title = raw;
        frag.append(a);
        last = match.index + raw.length;
      }}
      frag.append(text.slice(last));
      return frag;
    }}

    function formatted(text) {{
      var frag = D.createDocumentFragment();
      var parts = String(text).split(/\\*\\*(.+?)\\*\\*/g);
      for (var i = 0; i < parts.length; i++) {{
        if (i % 2 === 1) {{
          var strong = D.createElement('strong');
          strong.append(linkified(parts[i]));
          frag.append(strong);
        }} else {{
          frag.append(linkified(parts[i]));
        }}
      }}
      return frag;
    }}

    function addLine(cls) {{
      var el = D.createElement('div');
      el.className = cls;
      for (var i = 1; i < arguments.length; i++) el.append(arguments[i]);
      log.append(el);
      scrollDown();
      return el;
    }}

    function handoffButton(question) {{
      var btn = D.createElement('button');
      btn.type = 'button';
      btn.className = 'term-cmd';
      btn.textContent = '\\u2192 message ' + firstName.toLowerCase() + ' about this';
      btn.addEventListener('click', function() {{
        var nameEl = D.getElementById('cf-name');
        var msgEl = D.getElementById('cf-message');
        if (msgEl && !msgEl.value.trim()) {{
          msgEl.value = 'Hi ' + firstName + ', I asked the assistant on your portfolio: "' + question + '"\\n\\n';
        }}
        var contactSec = D.getElementById('contact');
        if (contactSec) contactSec.scrollIntoView({{ behavior: reducedMotion ? 'auto' : 'smooth' }});
        var target = (nameEl && !nameEl.value.trim()) ? nameEl : msgEl;
        setTimeout(function() {{ if (target) target.focus({{ preventScroll: true }}); }}, reducedMotion ? 0 : 600);
      }});
      return btn;
    }}

    function startSpinner(el, label) {{
      var frames = ['\\u280b','\\u2819','\\u2839','\\u2838','\\u283c','\\u2834','\\u2826','\\u2827','\\u2807','\\u280f'];
      var idx = 0;
      var glyph = D.createElement('span');
      glyph.className = 'term-spin';
      glyph.textContent = frames[0];
      var txt = D.createTextNode(' ' + label);
      el.replaceChildren(glyph, txt);
      var timer = reducedMotion ? null : setInterval(function() {{
        idx = (idx + 1) % frames.length;
        glyph.textContent = frames[idx];
      }}, 80);
      return {{
        label: function(v) {{ txt.data = ' ' + v; }},
        stop: function() {{ if (timer) clearInterval(timer); }}
      }};
    }}

    function typeOut(el, text) {{
      return new Promise(function(resolve) {{
        if (reducedMotion) {{
          el.replaceChildren(formatted(text));
          return resolve();
        }}
        var plain = text.replace(/\\*\\*/g, '');
        var node = D.createTextNode('');
        var caret = D.createElement('span');
        caret.className = 'term-caret';
        el.replaceChildren(node, caret);
        var step = Math.max(1, Math.ceil(plain.length / 75));
        var shown = 0;
        function tick() {{
          shown = Math.min(plain.length, shown + step);
          node.data = plain.slice(0, shown);
          scrollDown();
          if (shown < plain.length) return W.requestAnimationFrame(tick);
          el.replaceChildren(formatted(text));
          resolve();
        }}
        W.requestAnimationFrame(tick);
      }});
    }}

    function answerLocally(rawQ) {{
      var q = rawQ.toLowerCase().trim();
      var p = KB.profile || {{}};
      var projects = KB.projects || [];
      var certs = KB.certs || [];
      var exps = KB.experience || [];
      var achs = KB.achievements || [];
      var building = KB.building || [];
      var edus = KB.education || [];
      var links = KB.links || {{}};

      for (var i = 0; i < projects.length; i++) {{
        var pr = projects[i];
        var tLow = (pr.title || '').toLowerCase();
        if (tLow && tLow.length >= 3 && q.indexOf(tLow) !== -1) {{
          var techStr = (pr.tech || []).join(', ');
          var linkLine = pr.has_live ? ('Live Demo: ' + pr.preview + '\\nSource: ' + pr.source) : ('Source: ' + pr.source);
          return {{
            answer: '**' + pr.title + '**' + (pr.role ? (' — ' + pr.role) : '') + '\\n' + pr.desc +
                    (techStr ? ('\\nTech stack: ' + techStr) : '') + '\\n' + linkLine,
            contact: false
          }};
        }}
      }}

      for (var b = 0; b < building.length; b++) {{
        var bp = building[b];
        var bWords = (bp.name || '').toLowerCase().split(/\\s+/).filter(function(w) {{ return w.length > 3; }});
        if (bWords.some(function(w) {{ return q.indexOf(w) !== -1; }})) {{
          return {{
            answer: '**' + bp.name + '** (Currently Building)\\n' + bp.description +
                    '\\nStack: ' + (bp.stack || []).join(', ') +
                    (bp.repo ? ('\\nRepo: ' + bp.repo) : ''),
            contact: false
          }};
        }}
      }}

      for (var e = 0; e < exps.length; e++) {{
        var ex = exps[e];
        var orgLow = (ex.org || '').toLowerCase();
        var orgKey = orgLow.split(' ')[0];
        if (q.indexOf(orgLow) !== -1 || (orgKey.length >= 4 && q.indexOf(orgKey) !== -1)) {{
          var bText = (ex.bullets || []).map(function(x) {{ return '• ' + x; }}).join('\\n');
          return {{
            answer: '**' + ex.title + ' at ' + ex.org + '** (' + ex.start + ' – ' + ex.end + ', ' + ex.location + ')\\n' +
                    bText + (ex.tags && ex.tags.length ? ('\\nSkills used: ' + ex.tags.join(', ')) : ''),
            contact: false
          }};
        }}
      }}

      if (/(intern|experience|work|job|career|company|companies|bharat|tedx)/.test(q)) {{
        var expLines = exps.map(function(ex) {{
          return '**' + ex.title + ' — ' + ex.org + '** (' + ex.start + ' – ' + ex.end + '): ' + ((ex.bullets || [])[0] || '');
        }}).join('\\n');
        return {{ answer: expLines || 'Experience details are listed in the Experience section above.', contact: false }};
      }}

      if (/(project|build|built|repo|github|portfolio|app|ship)/.test(q)) {{
        var topP = projects.slice(0, 6).map(function(pr) {{
          return '• **' + pr.title + '** (' + (pr.tech || []).slice(0, 3).join(', ') + ') — ' + pr.desc;
        }}).join('\\n');
        var buildNote = building.length
          ? ('\\n\\nCurrently building: ' + building.map(function(x) {{ return '**' + x.name + '**'; }}).join(' and ') + '.')
          : '';
        return {{
          answer: 'Live from GitHub (' + projects.length + ' repositories):\\n' + topP + buildNote +
                  (links.github ? ('\\nGitHub: ' + links.github) : ''),
          contact: false
        }};
      }}

      if (/(cert|certificate|certification|credential|course|ibm|pearson)/.test(q) && !/(skill|tech|stack|language)/.test(q)) {{
        var cLines = certs.map(function(c) {{
          return '• **' + c.name + '**' + (c.issuer ? (' — ' + c.issuer) : '') + ' (' + c.status + ')';
        }}).join('\\n');
        return {{ answer: 'Live verified certifications (' + certs.length + '):\\n' + cLines, contact: false }};
      }}

      if (/(skill|tech|stack|language|framework|library|database|tool|python|ml|ai|sql)/.test(q)) {{
        var s = KB.skills || {{}};
        var lines = [];
        if (s.languages) lines.push('**Languages:** ' + s.languages.join(', '));
        if (s.libraries) lines.push('**AI/ML & Libraries:** ' + s.libraries.join(', '));
        if (s.databases) lines.push('**Databases & Cloud:** ' + s.databases.join(', '));
        if (s.tools)     lines.push('**Tools:** ' + s.tools.join(', '));
        if (/(cert|credential)/.test(q) && certs.length) {{
          lines.push('**Certifications (' + certs.length + '):** ' + certs.map(function(c) {{ return c.name + (c.issuer ? ' (' + c.issuer + ')' : ''); }}).join(', '));
        }}
        return {{ answer: lines.join('\\n'), contact: false }};
      }}

      if (/(achieve|award|hackathon|win|won|leader|whiteboard|media|prize)/.test(q)) {{
        var aLines = achs.map(function(a) {{
          return '• **' + a.title + '** (' + a.date + ') — ' + a.text;
        }}).join('\\n');
        return {{ answer: aLines || 'See the Achievements & Leadership section on this page.', contact: false }};
      }}

      if (/(edu|college|university|degree|iet|aktu|lucknow|study|student|graduat)/.test(q)) {{
        var eduLines = edus.map(function(ed) {{
          return '**' + ed.degree + '** at **' + (ed.full_org || ed.org) + '** (' + ed.date + ').\\n' + (ed.description || '');
        }}).join('\\n');
        return {{ answer: eduLines, contact: false }};
      }}

      if (/(contact|email|mail|reach|hire|resume|cv|linkedin|github|opportunit|available|status)/.test(q)) {{
        return {{
          answer: (p.name || 'Nishant Giri') + ' is currently **' + (p.status || 'open to opportunities') + '**.' +
                  (links.email ? ('\\nEmail: ' + links.email) : '') +
                  (links.linkedin ? ('\\nLinkedIn: ' + links.linkedin) : '') +
                  (links.github ? ('\\nGitHub: ' + links.github) : '') +
                  (links.resume ? ('\\nResume: ' + links.resume) : ''),
          contact: true
        }};
      }}

      if (/(who|about|intro|summary|bio|nishant|yourself|tell me about him|hello|hi|hey)/.test(q)) {{
        return {{
          answer: '**' + (p.name || 'Nishant Giri') + '** — ' + (p.headline || 'B.Tech CSE · IET Lucknow') + '.\\n' +
                  (p.about || '') + '\\nCurrently tracking **' + projects.length + ' live GitHub projects** and **' + certs.length + ' certifications**.',
          contact: false
        }};
      }}

      return {{
        answer: 'I only know what is on this portfolio page — try asking about **Bharat Work**, **live projects**, **skills**, **certifications**, **education**, **achievements**, or **contact/resume**.',
        contact: true
      }};
    }}

    async function fetchReply(question) {{
      if (KB.endpoint && /^https?:/i.test(KB.endpoint)) {{
        try {{
          var res = await fetch(KB.endpoint, {{
            method: 'POST',
            headers: {{ 'Content-Type': 'application/json' }},
            body: JSON.stringify({{ messages: history.slice(-6) }})
          }});
          var data = await res.json().catch(function() {{ return {{}}; }});
          if (res.ok && data.answer) return {{ ok: true, data: data }};
          if (data.retryAfter) return {{ ok: false, data: data }};
        }} catch (e) {{}}
      }}
      await new Promise(function(r) {{ setTimeout(r, 380); }});
      return {{ ok: true, data: answerLocally(question) }};
    }}

    async function ask(question) {{
      question = String(question || '').trim().slice(0, 300);
      if (!question || busy) return;
      busy = true;
      form.classList.add('is-busy');
      if (suggestions) suggestions.hidden = true;
      if (tryLabel) tryLabel.hidden = true;

      var sign = D.createElement('span');
      sign.className = 'term-q-sign';
      sign.textContent = '\\u276F';
      addLine('term-q', sign, ' ' + question);
      history.push({{ role: 'user', content: question }});

      var out = addLine('term-a');
      var spin = startSpinner(out, 'thinking...');
      setStatus('thinking', 'busy');

      var reply = await fetchReply(question);
      spin.stop();

      var answer = (reply.data && reply.data.answer) || 'Sorry, something went wrong. Please try again.';
      if (reply.ok) history.push({{ role: 'assistant', content: answer }});
      else history.pop();

      out.classList.toggle('is-error', !reply.ok);
      await typeOut(out, answer);
      if (reply.data && reply.data.contact) out.append(handoffButton(question));
      scrollDown();
      setStatus('online', '');
      busy = false;
      form.classList.remove('is-busy');
    }}

    card.addEventListener('click', function(e) {{
      if (e.target.closest('a, button, input') || String(W.getSelection && W.getSelection())) return;
      if (input) input.focus({{ preventScroll: true }});
    }});

    if (form) {{
      form.addEventListener('submit', function(e) {{
        e.preventDefault();
        var q = input ? input.value : '';
        if (input) input.value = '';
        ask(q);
      }});
    }}

    if (suggestions) {{
      suggestions.addEventListener('click', function(e) {{
        var btn = e.target.closest('button');
        if (btn) ask(btn.textContent);
      }});
    }}
  }}

  if (D.readyState === 'complete') {{
    setTimeout(initAskTerminal, 140);
  }} else {{
    W.addEventListener('load', function() {{ setTimeout(initAskTerminal, 140); }});
    setTimeout(initAskTerminal, 550);
  }}
}})();
</script>
"""
