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


def login(head):
    form = f'''<div class="auth-head">
  <h1 class="h4 mb-1">Sign in</h1>
  <p class="u-muted mb-0">Welcome back. Use your work account.</p>
</div>

<form data-validate data-success-title="Signed in" data-success-text="This is a front-end demo, so nothing was sent.">
  <div class="mb-3">
    <label class="form-label" for="li-email">Email</label>
    <input class="form-control form-control-lg" id="li-email" type="email" required
           autocomplete="username" placeholder="name@company.com" data-label="Email">
    <div class="invalid-feedback"></div>
  </div>

  <div class="mb-3">
    <div class="d-flex justify-content-between align-items-center">
      <label class="form-label mb-0" for="li-pw">Password</label>
      <a href="forgot-password.html" style="font-size:var(--fs-sm)">Forgot it?</a>
    </div>
    <div class="input-group mt-1">
      <input class="form-control form-control-lg" id="li-pw" type="password" required
             autocomplete="current-password" data-label="Password">
      <button class="btn btn-outline-secondary" type="button" data-toggle-password="#li-pw"
              aria-label="Show password"><i class="bi bi-eye" aria-hidden="true"></i></button>
    </div>
    <div class="invalid-feedback"></div>
  </div>

  <div class="d-flex justify-content-between align-items-center mb-4">
    <div class="form-check mb-0">
      <input class="form-check-input" type="checkbox" id="li-remember" checked>
      <label class="form-check-label" for="li-remember">Keep me signed in</label>
    </div>
  </div>

  <button class="btn btn-primary btn-lg w-100" type="submit">Sign in</button>

  <div class="auth-divider"><span>or continue with</span></div>

  <div class="d-flex gap-2">
    <button class="btn btn-outline-secondary flex-fill" type="button">
      <i class="bi bi-google" aria-hidden="true"></i> Google</button>
    <button class="btn btn-outline-secondary flex-fill" type="button">
      <i class="bi bi-github" aria-hidden="true"></i> GitHub</button>
  </div>

  <p class="auth-foot">New here? <a href="register.html">Create an account</a></p>
</form>'''
    return _split(form)
