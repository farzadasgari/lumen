import pages_dash as D
import pages_apps as A
import pages_ui as U
import pages_admin as M
import pages_auth as X
import pages_more as N


def build(render, head):
    out = []

    def p(path, title, desc, fn, active="", trail=None, bare=False, script=""):
        out.append(render(path, title, desc, fn(head), active=active,
                          trail=trail, bare=bare, script=script))

    p("index.html", "Analytics",
      "A premium Bootstrap 5 admin dashboard and UI design system with 40 theme combinations.",
      D.analytics, "dash.analytics", [("Dashboards", None), ("Analytics", None)],
      script="dash-analytics")

    p("pages/dashboards/ecommerce.html", "E-commerce dashboard",
      "Storefront performance, orders and stock levels.",
      D.ecommerce, "dash.ecommerce", [("Dashboards", None), ("E-commerce", None)],
      script="dash-ecommerce")

    p("pages/dashboards/crm.html", "CRM dashboard",
      "Leads, pipeline and deals closing this month.",
      D.crm, "dash.crm", [("Dashboards", None), ("CRM", None)], script="dash-crm")

    p("pages/dashboards/finance.html", "Finance dashboard",
      "Balance, cash flow, transactions and invoices.",
      D.finance, "dash.finance", [("Dashboards", None), ("Finance", None)], script="dash-finance")

    p("pages/dashboards/projects.html", "Projects dashboard",
      "Delivery status, sprint burndown and team load.",
      D.project, "dash.projects", [("Dashboards", None), ("Projects", None)], script="dash-project")

    p("pages/dashboards/ai.html", "AI platform dashboard",
      "Inference, training runs and GPU cluster health.",
      D.ai, "dash.ai", [("Dashboards", None), ("AI / ML", None)], script="dash-ai")

    p("pages/applications/mail.html", "Mail", "A shared team inbox.",
      A.mail, "mail", [("Applications", None), ("Mail", None)])

    p("pages/applications/chat.html", "Chat", "Direct messages and team channels.",
      A.chat, "chat", [("Applications", None), ("Chat", None)])

    p("pages/applications/calendar.html", "Calendar", "Month, week, day and agenda views.",
      A.calendar, "calendar", [("Applications", None), ("Calendar", None)])

    p("pages/applications/kanban.html", "Tasks", "A drag-and-drop kanban board.",
      A.kanban, "tasks.kanban", [("Applications", None), ("Tasks", None)])

    p("pages/applications/file-manager.html", "Files", "Shared workspace storage.",
      A.file_manager, "files", [("Applications", None), ("Files", None)])

    p("pages/users/list.html", "Users", "Everyone with access to this workspace.",
      M.users_list, "users.list", [("Users", None), ("All users", None)])

    p("pages/users/profile.html", "User profile", "Profile, security and connected accounts.",
      M.user_profile, "users.profile", [("Users", None), ("Profile", None)])

    p("pages/users/roles.html", "Roles & permissions", "What each role can do.",
      M.roles, "users.roles", [("Users", None), ("Roles", None)])

    p("pages/e-commerce/products.html", "Products", "The full product catalogue.",
      M.products, "products.list", [("Commerce", None), ("Products", None)])

    p("pages/e-commerce/product-detail.html", "Product detail", "A single product.",
      M.product_detail, "products.detail",
      [("Commerce", None), ("Products", "pages/e-commerce/products.html"), ("Detail", None)],
      script="product-detail")

    p("pages/e-commerce/orders.html", "Orders", "Everything customers have bought.",
      M.orders, "orders.list", [("Commerce", None), ("Orders", None)])

    p("pages/e-commerce/invoice-detail.html", "Invoice", "A printable invoice.",
      M.invoice, "invoices.detail", [("Commerce", None), ("Invoice", None)])

    p("pages/settings/general.html", "Settings", "Workspace configuration.",
      M.settings_general, "settings.general", [("Settings", None), ("General", None)])

    p("pages/settings/security.html", "Security", "Account protection and access history.",
      M.settings_security, "settings.security", [("Settings", None), ("Security", None)])

    p("pages/settings/billing.html", "Billing & plans", "Subscription, usage and invoices.",
      M.settings_billing, "settings.billing", [("Settings", None), ("Billing", None)])

    p("pages/settings/api-keys.html", "API keys", "Keys that can act on this workspace.",
      M.api_keys, "settings.api", [("Settings", None), ("API keys", None)])

    p("pages/components/buttons.html", "Buttons", "Every button variant, size, shape and state.",
      U.buttons, "components.buttons", [("Components", None), ("Buttons", None)])

    p("pages/components/cards.html", "Cards", "Containers from plain surfaces to statistic widgets.",
      U.cards_page, "components.cards", [("Components", None), ("Cards", None)])

    p("pages/components/alerts.html", "Alerts & badges", "Status that survives greyscale.",
      U.alerts_badges, "components.alerts", [("Components", None), ("Alerts & badges", None)])

    p("pages/components/navigation.html", "Navigation", "Breadcrumbs, tabs, pagination and steps.",
      U.navigation, "components.navigation", [("Components", None), ("Navigation", None)])

    p("pages/components/overlays.html", "Modals & overlays", "Dialogs, sheets, dropdowns and toasts.",
      U.overlays, "components.overlays", [("Components", None), ("Overlays", None)])

    p("pages/components/feedback.html", "Feedback & loading", "Spinners, skeletons, progress and gauges.",
      U.feedback, "components.feedback", [("Components", None), ("Feedback", None)])

    p("pages/components/data-display.html", "Data display", "Avatars, lists, timelines and ranked bars.",
      U.data_display, "components.data", [("Components", None), ("Data display", None)])

    p("pages/components/empty-states.html", "Empty & error states", "An empty screen is an invitation to act.",
      U.empty_states, "components.empty", [("Components", None), ("Empty states", None)])

    p("pages/forms/elements.html", "Form controls", "Every input in the system.",
      U.form_elements, "forms.elements", [("Forms", None), ("Controls", None)])

    p("pages/forms/layouts.html", "Form layouts", "The same controls, arranged for different jobs.",
      U.form_layouts, "forms.layouts", [("Forms", None), ("Layouts", None)])

    p("pages/forms/validation.html", "Validation", "Client-side validation that helps rather than nags.",
      U.form_validation, "forms.validation", [("Forms", None), ("Validation", None)])

    p("pages/tables/basic.html", "Table styles", "Six presentations of the same data.",
      U.tables_basic, "tables.basic", [("Tables", None), ("Styles", None)])

    p("pages/tables/data-table.html", "Data table", "Search, sort, filter, page, select and hide columns.",
      U.data_table, "tables.data", [("Tables", None), ("Data table", None)])

    p("pages/tables/responsive.html", "Mobile table strategies", "Four answers to the same problem.",
      U.tables_mobile, "tables.responsive", [("Tables", None), ("Mobile strategies", None)])

    p("pages/utilities/colors.html", "Colour", "Ten palettes and the semantic roles they fill.",
      M.colors, "tokens.colors", [("Foundations", None), ("Colour", None)])

    p("pages/utilities/typography.html", "Typography", "The type scale and the two families.",
      M.typography, "tokens.type", [("Foundations", None), ("Typography", None)])

    p("pages/utilities/spacing.html", "Spacing & radius", "A 4px grid, five radii, five elevations.",
      M.spacing, "tokens.spacing", [("Foundations", None), ("Spacing", None)])

    p("pages/components/icons.html", "Icons", "Bootstrap Icons, used consistently.",
      M.icons, "components.icons", [("Foundations", None), ("Icons", None)])

    p("pages/utilities/charts.html", "Charts", "Eleven chart types that follow the theme.",
      M.charts_page, "charts", [("Foundations", None), ("Charts", None)], script="charts-gallery")

    p("pages/utilities/maps.html", "Maps", "Schematic maps with no API key and no network call.",
      M.maps, "maps", [("Foundations", None), ("Maps", None)])

    p("pages/utilities/responsive-lab.html", "Responsive lab", "Preview any page at a real device width.",
      M.responsive_lab, "tokens.lab", [("Foundations", None), ("Responsive lab", None)],
      script="responsive-lab")

    p("pages/utilities/status.html", "System status", "Live health of every service.",
      M.system_status, "status", [("System status", None)])

    p("pages/utilities/notifications.html", "Notifications", "Everything that happened, newest first.",
      M.notifications, "notifications", [("Notifications", None)])

    p("pages/applications/tasks.html", "Task list", "The board as a sortable list.",
      N.task_list, "tasks.list", [("Tasks", None), ("Task list", None)])

    p("pages/e-commerce/product-edit.html", "Add product", "Create a catalogue item.",
      N.product_edit, "products.edit", [("Commerce", None), ("Add product", None)])

    p("pages/e-commerce/inventory.html", "Inventory", "Stock on hand by warehouse.",
      N.inventory, "products.inventory", [("Commerce", None), ("Inventory", None)])

    p("pages/e-commerce/order-detail.html", "Order detail", "A single order end to end.",
      N.order_detail, "orders.detail", [("Commerce", None), ("Order detail", None)])

    p("pages/e-commerce/customers.html", "Customers", "Everyone who has bought something.",
      N.customers, "orders.customers", [("Commerce", None), ("Customers", None)])

    p("pages/e-commerce/invoices.html", "Invoices", "Everything billed and outstanding.",
      N.invoices, "invoices.list", [("Commerce", None), ("Invoices", None)])

    p("pages/users/teams.html", "Teams", "How the workspace is organised.",
      N.teams, "users.teams", [("People", None), ("Teams", None)])

    p("pages/forms/wizard.html", "Multi-step wizard", "A sequential form.",
      N.wizard, "forms.wizard", [("Forms", None), ("Wizard", None)])

    p("pages/settings/appearance.html", "Appearance", "How this interface looks, for you.",
      N.appearance, "settings.appearance", [("Settings", None), ("Appearance", None)])

    p("pages/settings/notifications.html", "Notification settings",
      "Which events reach you, and how.",
      N.settings_notifications, "settings.notifications",
      [("Settings", None), ("Notifications", None)])

    p("pages/utilities/pricing.html", "Plans & pricing", "Three plans, no usage surprises.",
      N.pricing, "pricing", [("Plans & pricing", None)])

    p("pages/utilities/search.html", "Search results", "Results across every record type.",
      N.search_results, "search", [("Search results", None)])

    auth = [
        ("login.html", "Sign in", "Sign in to your workspace.", X.login),
        ("register.html", "Create account", "Create a LUMEN account.", X.register),
        ("forgot-password.html", "Forgot password", "Request a password reset link.", X.forgot_password),
        ("reset-password.html", "Reset password", "Choose a new password.", X.reset_password),
        ("verify-email.html", "Verify email", "Confirm your email address.", X.verify_email),
        ("two-factor.html", "Two-factor", "Enter your authentication code.", X.two_factor),
        ("lock-screen.html", "Lock screen", "Your session is locked.", X.lock_screen),
    ]
    for f, t, d, fn in auth:
        p("pages/authentication/" + f, t, d, fn, bare=True)

    errs = [
        ("maintenance.html", "Maintenance", "Back in about an hour.", N.maintenance),
        ("coming-soon.html", "Coming soon", "Workflow automation ships in October.", N.coming_soon),
        ("404.html", "Page not found", "We cannot find that page.", X.error_404),
        ("403.html", "Access denied", "You do not have access to this page.", X.error_403),
        ("500.html", "Server error", "Something broke on our side.", X.error_500),
        ("503.html", "Maintenance", "Down for scheduled maintenance.", X.error_503),
    ]
    for f, t, d, fn in errs:
        p("pages/errors/" + f, t, d, fn, bare=True)

    return out
