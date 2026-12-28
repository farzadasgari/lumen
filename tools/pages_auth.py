from parts import avatar, badge, btn, status

BRAND = '''<a class="auth-brand" href="../../index.html">
  <span class="brand-mark">N</span>
  <span class="brand-name">LUMEN</span>
</a>'''


def _aside():
    return f'''<aside class="auth-aside">
  <div>
    {BRAND}
    <blockquote class="auth-quote">
      <p>We replaced three internal tools with this. The part nobody expected to matter — the theme
         customizer — is what got the finance team to actually open it.</p>
      <footer>Dana Reyes · Platform lead, Northwind Labs</footer>
    </blockquote>
    <div class="auth-stats">
      <div><span class="auth-stat-num">40</span><span class="auth-stat-cap">Theme combinations</span></div>
      <div><span class="auth-stat-num">99.98%</span><span class="auth-stat-cap">Uptime this quarter</span></div>
      <div><span class="auth-stat-num">248</span><span class="auth-stat-cap">People on this workspace</span></div>
    </div>
  </div>
</aside>'''


def _split(form_html):
    return f'''<div class="auth-split">
  {_aside()}
  <div class="auth-split-form"><div class="auth-card">{form_html}</div></div>
</div>'''


def _centred(form_html, wide=False):
    return f'''<div class="auth-centered">
  <div class="auth-card{" auth-card-wide" if wide else ""}">
    <div class="text-center mb-4">{BRAND}</div>
    {form_html}
  </div>
</div>'''
