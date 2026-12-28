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


def register(head):
    form = f'''<div class="auth-head">
  <h1 class="h4 mb-1">Create your account</h1>
  <p class="u-muted mb-0">Free for 14 days. No card needed.</p>
</div>

<form data-validate data-success-title="Account created">
  <div class="row g-3">
    <div class="col-12 col-sm-6">
      <label class="form-label" for="rg-first">First name</label>
      <input class="form-control" id="rg-first" type="text" required data-label="First name" autocomplete="given-name">
      <div class="invalid-feedback"></div>
    </div>
    <div class="col-12 col-sm-6">
      <label class="form-label" for="rg-last">Last name</label>
      <input class="form-control" id="rg-last" type="text" required data-label="Last name" autocomplete="family-name">
      <div class="invalid-feedback"></div>
    </div>
    <div class="col-12">
      <label class="form-label" for="rg-email">Work email</label>
      <input class="form-control" id="rg-email" type="email" required data-label="Work email" autocomplete="username">
      <div class="invalid-feedback"></div>
    </div>
    <div class="col-12">
      <label class="form-label" for="rg-pw">Password</label>
      <div class="input-group">
        <input class="form-control" id="rg-pw" type="password" required minlength="8"
               data-label="Password" autocomplete="new-password">
        <button class="btn btn-outline-secondary" type="button" data-toggle-password="#rg-pw"
                aria-label="Show password"><i class="bi bi-eye" aria-hidden="true"></i></button>
      </div>
      <div class="invalid-feedback"></div>
      <div class="mt-2" data-strength-for="#rg-pw" role="progressbar" aria-valuemin="0" aria-valuemax="100"
           aria-label="Password strength">
        <div class="progress"><div class="progress-bar" style="width:0"></div></div>
        <p class="form-hint mb-0"><span data-strength-label></span></p>
      </div>
    </div>
    <div class="col-12">
      <div class="form-check">
        <input class="form-check-input" type="checkbox" id="rg-terms" required>
        <label class="form-check-label" for="rg-terms">I accept the terms of service and privacy policy</label>
        <div class="invalid-feedback"></div>
      </div>
    </div>
    <div class="col-12">
      <button class="btn btn-primary btn-lg w-100" type="submit">Create account</button>
    </div>
  </div>

  <p class="auth-foot">Already have an account? <a href="login.html">Sign in</a></p>
</form>'''
    return _split(form)


def forgot_password(head):
    form = f'''<div class="auth-head text-center">
  <h1 class="h4 mb-1">Reset your password</h1>
  <p class="u-muted mb-0">Enter your email and we will send you a link.</p>
</div>

<form data-validate data-success-title="Check your inbox"
      data-success-text="If that address has an account, a reset link is on its way.">
  <div class="mb-4">
    <label class="form-label" for="fp-email">Email</label>
    <input class="form-control form-control-lg" id="fp-email" type="email" required
           placeholder="name@company.com" data-label="Email" autocomplete="username">
    <div class="invalid-feedback"></div>
  </div>
  <button class="btn btn-primary btn-lg w-100" type="submit">Send reset link</button>
  <p class="auth-foot"><a href="login.html"><i class="bi bi-arrow-left" aria-hidden="true"></i> Back to sign in</a></p>
</form>'''
    return _centred(form)


def reset_password(head):
    form = f'''<div class="auth-head text-center">
  <h1 class="h4 mb-1">Choose a new password</h1>
  <p class="u-muted mb-0">Signing in again everywhere is not required.</p>
</div>

<form data-validate data-success-title="Password changed">
  <div class="mb-3">
    <label class="form-label" for="rp-pw">New password</label>
    <input class="form-control form-control-lg" id="rp-pw" type="password" required minlength="8"
           data-label="New password" autocomplete="new-password">
    <div class="invalid-feedback"></div>
    <div class="mt-2" data-strength-for="#rp-pw" role="progressbar" aria-valuemin="0" aria-valuemax="100"
         aria-label="Password strength">
      <div class="progress"><div class="progress-bar" style="width:0"></div></div>
      <p class="form-hint mb-0"><span data-strength-label></span></p>
    </div>
  </div>
  <div class="mb-4">
    <label class="form-label" for="rp-pw2">Confirm new password</label>
    <input class="form-control form-control-lg" id="rp-pw2" type="password" required
           data-match="#rp-pw" data-label="Confirmation" autocomplete="new-password">
    <div class="invalid-feedback"></div>
  </div>
  <button class="btn btn-primary btn-lg w-100" type="submit">Save new password</button>
  <p class="auth-foot"><a href="login.html">Back to sign in</a></p>
</form>'''
    return _centred(form)


def verify_email(head):
    form = f'''<div class="auth-head text-center">
  <div class="empty-art mx-auto mb-3"><i class="bi bi-envelope-check" aria-hidden="true"></i></div>
  <h1 class="h4 mb-1">Check your email</h1>
  <p class="u-muted mb-0">We sent a six-digit code to <strong>farah@lumen.dev</strong>.</p>
</div>

<form data-validate data-success-title="Email verified">
  <label class="form-label" for="ve-1">Verification code</label>
  <div class="otp-group mb-2">
    <input class="otp-input" type="text" id="ve-1"><input class="otp-input" type="text">
    <input class="otp-input" type="text"><input class="otp-input" type="text">
    <input class="otp-input" type="text"><input class="otp-input" type="text">
  </div>
  <p class="form-hint mb-4">Paste the whole code into any box and it fills the row.</p>
  <button class="btn btn-primary btn-lg w-100" type="submit">Verify email</button>
  <p class="auth-foot">Nothing arrived? <a href="#">Send it again</a> · <a href="login.html">Use another account</a></p>
</form>'''
    return _centred(form)


def two_factor(head):
    form = f'''<div class="auth-head text-center">
  <div class="empty-art mx-auto mb-3"><i class="bi bi-shield-lock" aria-hidden="true"></i></div>
  <h1 class="h4 mb-1">Two-factor authentication</h1>
  <p class="u-muted mb-0">Enter the code from your authenticator app.</p>
</div>

<form data-validate data-success-title="Verified">
  <label class="form-label" for="tf-1">Authentication code</label>
  <div class="otp-group mb-2">
    <input class="otp-input" type="text" id="tf-1"><input class="otp-input" type="text">
    <input class="otp-input" type="text"><input class="otp-input" type="text">
    <input class="otp-input" type="text"><input class="otp-input" type="text">
  </div>
  <div class="form-check mb-4">
    <input class="form-check-input" type="checkbox" id="tf-trust">
    <label class="form-check-label" for="tf-trust">Trust this device for 30 days</label>
  </div>
  <button class="btn btn-primary btn-lg w-100" type="submit">Verify</button>
  <p class="auth-foot">Lost your device? <a href="#">Use a recovery code</a></p>
</form>'''
    return _centred(form)


def lock_screen(head):
    form = f'''<div class="auth-head text-center">
  {avatar("FA", cls="avatar-2xl avatar-primary avatar-ring mb-3")}
  <h1 class="h4 mb-1">Farah Adler</h1>
  <p class="u-muted mb-0">Your session is locked. Enter your password to carry on.</p>
</div>

<form data-validate data-success-title="Unlocked">
  <div class="mb-4">
    <label class="form-label sr-only" for="lk-pw">Password</label>
    <div class="input-group">
      <input class="form-control form-control-lg" id="lk-pw" type="password" required
             placeholder="Password" data-label="Password" autocomplete="current-password">
      <button class="btn btn-outline-secondary" type="button" data-toggle-password="#lk-pw"
              aria-label="Show password"><i class="bi bi-eye" aria-hidden="true"></i></button>
    </div>
    <div class="invalid-feedback"></div>
  </div>
  <button class="btn btn-primary btn-lg w-100" type="submit">Unlock</button>
  <p class="auth-foot">Not you? <a href="login.html">Sign in as someone else</a></p>
</form>'''
    return _centred(form)


def _error(code, title, text, actions, icon):
    return f'''<div class="error-page">
  <div class="error-body">
    {BRAND}
    <p class="error-code" aria-hidden="true">{code}</p>
    <h1 class="h3 mb-2">{title}</h1>
    <p class="u-muted mb-4">{text}</p>
    <div class="error-actions">{actions}</div>
  </div>
</div>'''


def error_404(head):
    return _error("404", "We cannot find that page",
                  "The link may be out of date, or the page may have been renamed. "
                  "Search is usually faster than guessing the URL.",
                  btn("Back to dashboard", href="../../index.html", icon="bi-house") + " "
                  + btn("Search", variant="outline-secondary", icon="bi-search",
                        attrs='data-action="open-palette"'),
                  "bi-compass")


def error_403(head):
    return _error("403", "You do not have access",
                  "This page needs the Billing role. A workspace owner can grant it in "
                  "Settings, under Roles and permissions.",
                  f'{btn("Back to dashboard", href="../../index.html", icon="bi-house")} '
                  f'{btn("Request access", variant="outline-secondary", icon="bi-envelope")}',
                  "bi-shield-lock")


def error_500(head):
    return _error("500", "Something broke on our side",
                  "The error has been logged and the on-call engineer has been paged. "
                  "Nothing you were working on was lost.",
                  f'{btn("Try again", icon="bi-arrow-clockwise")} '
                  f'{btn("System status", variant="outline-secondary", icon="bi-activity", href="../utilities/status.html")}',
                  "bi-bug")


def error_503(head):
    return _error("503", "Down for scheduled maintenance",
                  "We are upgrading the database. This window closes at 04:00 UTC and "
                  "no data is affected.",
                  f'{btn("System status", icon="bi-activity", href="../utilities/status.html")} '
                  f'{btn("Back to dashboard", variant="outline-secondary", href="../../index.html")}',
                  "bi-cone-striped")
