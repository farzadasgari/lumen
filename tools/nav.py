NAV = [
    {
        'title': 'Overview',
        'items': [
            {'key': 'dash', 'label': 'Dashboards', 'icon': 'bi-grid-1x2', 'badge': '6', 'children': [
                {'key': 'dash.analytics', 'label': 'Analytics', 'url': 'index.html'},
                {'key': 'dash.ecommerce', 'label': 'E-Commerce', 'url': 'pages/dashboards/ecommerce.html'},
                {'key': 'dash.crm', 'label': 'CRM', 'url': 'pages/dashboards/crm.html'},
                {'key': 'dash.finance', 'label': 'Finance', 'url': 'pages/dashboards/finance.html'},
                {'key': 'dash.projects', 'label': 'Projects', 'url': 'pages/dashboards/projects.html'},
                {'key': 'dash.ai', 'label': 'AI Platform', 'url': 'pages/dashboards/ai.html'},
            ]},
            {'key': 'status', 'label': 'System status', 'icon': 'bi-activity', 'url': 'pages/utilities/status.html'},
        ]
    },
    {
        'title': 'Workspace',
        'items': [
            {'key': 'mail', 'label': 'Mail', 'icon': 'bi-envelope', 'url': 'pages/applications/mail.html',
             'badge': '12', 'accent': True},
            {'key': 'chat', 'label': 'Chat', 'icon': 'bi-chat-dots', 'url': 'pages/applications/chat.html',
             'badge': '3', 'accent': True},
            {'key': 'calendar', 'label': 'Calendar', 'icon': 'bi-calendar3', 'url': 'pages/applications/calendar.html'},
            {'key': 'files', 'label': 'Files', 'icon': 'bi-folder2-open',
             'url': 'pages/applications/file-manager.html'},
            {'key': 'tasks', 'label': 'Tasks', 'icon': 'bi-check2-square', 'children': [
                {'key': 'tasks.list', 'label': 'Task list', 'url': 'pages/applications/tasks.html'},
                {'key': 'tasks.kanban', 'label': 'Kanban board', 'url': 'pages/applications/kanban.html'},
            ]},
        ]
    },
    {
        'title': 'Commerce',
        'items': [
            {'key': 'products', 'label': 'Products', 'icon': 'bi-box-seam', 'children': [
                {'key': 'products.list', 'label': 'All products', 'url': 'pages/e-commerce/products.html'},
                {'key': 'products.detail', 'label': 'Product detail', 'url': 'pages/e-commerce/product-detail.html'},
                {'key': 'products.edit', 'label': 'Add product', 'url': 'pages/e-commerce/product-edit.html'},
                {'key': 'products.inventory', 'label': 'Inventory', 'url': 'pages/e-commerce/inventory.html'},
            ]},
            {'key': 'orders', 'label': 'Orders', 'icon': 'bi-receipt', 'children': [
                {'key': 'orders.list', 'label': 'All orders', 'url': 'pages/e-commerce/orders.html'},
                {'key': 'orders.detail', 'label': 'Order detail', 'url': 'pages/e-commerce/order-detail.html'},
                {'key': 'orders.customers', 'label': 'Customers', 'url': 'pages/e-commerce/customers.html'},
            ]},
            {'key': 'invoices', 'label': 'Invoices', 'icon': 'bi-file-earmark-text', 'children': [
                {'key': 'invoices.list', 'label': 'Invoice list', 'url': 'pages/e-commerce/invoices.html'},
                {'key': 'invoices.detail', 'label': 'Invoice detail', 'url': 'pages/e-commerce/invoice-detail.html'},
            ]},
            {'key': 'pricing', 'label': 'Plans & pricing', 'icon': 'bi-tags', 'url': 'pages/utilities/pricing.html'},
        ]
    },
    {
        'title': 'People',
        'items': [
            {'key': 'users', 'label': 'Users', 'icon': 'bi-people', 'children': [
                {'key': 'users.list', 'label': 'All users', 'url': 'pages/users/list.html'},
                {'key': 'users.profile', 'label': 'Profile', 'url': 'pages/users/profile.html'},
                {'key': 'users.roles', 'label': 'Roles & permissions', 'url': 'pages/users/roles.html'},
                {'key': 'users.teams', 'label': 'Teams', 'url': 'pages/users/teams.html'},
            ]},
        ]
    },
    {
        'title': 'Design system',
        'items': [
            {'key': 'components', 'label': 'Components', 'icon': 'bi-boxes', 'badge': '9', 'children': [
                {'key': 'components.buttons', 'label': 'Buttons', 'url': 'pages/components/buttons.html'},
                {'key': 'components.cards', 'label': 'Cards', 'url': 'pages/components/cards.html'},
                {'key': 'components.alerts', 'label': 'Alerts & toasts', 'url': 'pages/components/alerts.html'},
                {'key': 'components.navigation', 'label': 'Navigation', 'url': 'pages/components/navigation.html'},
                {'key': 'components.overlays', 'label': 'Overlays', 'url': 'pages/components/overlays.html'},
                {'key': 'components.feedback', 'label': 'Feedback & loading', 'url': 'pages/components/feedback.html'},
                {'key': 'components.data', 'label': 'Data display', 'url': 'pages/components/data-display.html'},
                {'key': 'components.empty', 'label': 'Empty & error states',
                 'url': 'pages/components/empty-states.html'},
                {'key': 'components.icons', 'label': 'Icons', 'url': 'pages/components/icons.html'},
            ]},
            {'key': 'forms', 'label': 'Forms', 'icon': 'bi-input-cursor-text', 'children': [
                {'key': 'forms.elements', 'label': 'Controls', 'url': 'pages/forms/elements.html'},
                {'key': 'forms.layouts', 'label': 'Layouts', 'url': 'pages/forms/layouts.html'},
                {'key': 'forms.validation', 'label': 'Validation', 'url': 'pages/forms/validation.html'},
                {'key': 'forms.wizard', 'label': 'Multi-step wizard', 'url': 'pages/forms/wizard.html'},
            ]},
            {'key': 'tables', 'label': 'Tables', 'icon': 'bi-table', 'children': [
                {'key': 'tables.basic', 'label': 'Table styles', 'url': 'pages/tables/basic.html'},
                {'key': 'tables.data', 'label': 'Advanced data table', 'url': 'pages/tables/data-table.html'},
                {'key': 'tables.responsive', 'label': 'Mobile strategies', 'url': 'pages/tables/responsive.html'},
            ]},
            {'key': 'charts', 'label': 'Charts', 'icon': 'bi-bar-chart-line', 'url': 'pages/utilities/charts.html'},
            {'key': 'maps', 'label': 'Maps', 'icon': 'bi-geo-alt', 'url': 'pages/utilities/maps.html'},
            {'key': 'tokens', 'label': 'Foundations', 'icon': 'bi-palette', 'children': [
                {'key': 'tokens.colors', 'label': 'Colour', 'url': 'pages/utilities/colors.html'},
                {'key': 'tokens.type', 'label': 'Typography', 'url': 'pages/utilities/typography.html'},
                {'key': 'tokens.spacing', 'label': 'Spacing & radius', 'url': 'pages/utilities/spacing.html'},
                {'key': 'tokens.lab', 'label': 'Responsive lab', 'url': 'pages/utilities/responsive-lab.html'},
            ]},
        ]
    },
    {
        'title': 'Account',
        'items': [
            {'key': 'settings', 'label': 'Settings', 'icon': 'bi-sliders', 'children': [
                {'key': 'settings.general', 'label': 'General', 'url': 'pages/settings/general.html'},
                {'key': 'settings.appearance', 'label': 'Appearance', 'url': 'pages/settings/appearance.html'},
                {'key': 'settings.security', 'label': 'Security', 'url': 'pages/settings/security.html'},
                {'key': 'settings.notifications', 'label': 'Notifications', 'url': 'pages/settings/notifications.html'},
                {'key': 'settings.billing', 'label': 'Billing', 'url': 'pages/settings/billing.html'},
                {'key': 'settings.api', 'label': 'API keys', 'url': 'pages/settings/api-keys.html'},
            ]},
            {'key': 'notifications', 'label': 'Notifications', 'icon': 'bi-bell',
             'url': 'pages/utilities/notifications.html'},
            {'key': 'search', 'label': 'Search results', 'icon': 'bi-search', 'url': 'pages/utilities/search.html'},
            {'key': 'auth', 'label': 'Authentication', 'icon': 'bi-shield-lock', 'children': [
                {'key': 'auth.login', 'label': 'Sign in', 'url': 'pages/authentication/login.html'},
                {'key': 'auth.register', 'label': 'Create account', 'url': 'pages/authentication/register.html'},
                {'key': 'auth.forgot', 'label': 'Forgot password', 'url': 'pages/authentication/forgot-password.html'},
                {'key': 'auth.reset', 'label': 'Reset password', 'url': 'pages/authentication/reset-password.html'},
                {'key': 'auth.verify', 'label': 'Verify email', 'url': 'pages/authentication/verify-email.html'},
                {'key': 'auth.2fa', 'label': 'Two-factor', 'url': 'pages/authentication/two-factor.html'},
                {'key': 'auth.lock', 'label': 'Lock screen', 'url': 'pages/authentication/lock-screen.html'},
            ]},
            {'key': 'errors', 'label': 'Error pages', 'icon': 'bi-exclamation-octagon', 'children': [
                {'key': 'errors.404', 'label': '404 — Not found', 'url': 'pages/errors/404.html'},
                {'key': 'errors.403', 'label': '403 — Forbidden', 'url': 'pages/errors/403.html'},
                {'key': 'errors.500', 'label': '500 — Server error', 'url': 'pages/errors/500.html'},
                {'key': 'errors.503', 'label': '503 — Unavailable', 'url': 'pages/errors/503.html'},
                {'key': 'errors.maintenance', 'label': 'Maintenance', 'url': 'pages/errors/maintenance.html'},
                {'key': 'errors.soon', 'label': 'Coming soon', 'url': 'pages/errors/coming-soon.html'},
            ]},
        ]
    },
]
