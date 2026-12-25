from parts import (avatar, badge, btn, card, datatable, demo, empty, field, gauge,
                   grid, icon_btn, media_rows, progress, ranked, row, row_check,
                   section, status, table, tabs, timeline, toolbar)


def buttons(head):
    variants = " ".join(btn(n.capitalize(), variant=n) for n in
                        ["primary", "secondary", "success", "danger", "warning", "info", "light", "dark"])
    outlines = " ".join(btn(n.capitalize(), variant=f"outline-{n}") for n in
                        ["primary", "secondary", "success", "danger"])
    ghosts = (btn("Ghost", variant="ghost") + " " + btn("Ghost primary", variant="ghost-primary")
              + " " + btn("Link", variant="link") + " " + btn("Gradient", variant="gradient"))
    sizes = " ".join(btn(s.upper(), variant="primary", size=s) for s in ["xs", "sm"]) + " " + \
            btn("MD", variant="primary") + " " + " ".join(
        btn(s.upper(), variant="primary", size=s) for s in ["lg", "xl"])
    shapes = (btn("Square", variant="outline-secondary", cls="btn-square") + " "
              + btn("Rounded", variant="outline-secondary") + " "
              + btn("Pill", variant="outline-secondary", cls="btn-pill") + " "
              + icon_btn("bi-heart", "Like") + " "
              + '<button type="button" class="btn btn-primary btn-circle" aria-label="Add"><i class="bi bi-plus-lg" aria-hidden="true"></i></button>')
    icons = (btn("Download", variant="primary", icon="bi-download") + " "
             + btn("Continue", variant="outline-secondary", icon_end="bi-arrow-right") + " "
             + icon_btn("bi-three-dots", "More options"))
    states = (btn("Save changes", variant="primary", attrs="data-demo-loading") + " "
              + btn("Disabled", variant="primary", attrs="disabled") + " "
              + btn("Disabled outline", variant="outline-secondary", attrs="disabled"))

    return f'''{head("Buttons", "Every variant, size, shape and state in the system.")}
{card(f"""
{demo("Solid variants", variants, '<button type="button" class="btn btn-primary">Primary</button>')}
{demo("Outline variants", outlines, '<button type="button" class="btn btn-outline-primary">Primary</button>')}
{demo("Quiet variants", ghosts, '<button type="button" class="btn btn-ghost">Ghost</button>',
      note="Ghost and link carry no border until hovered")}
{demo("Sizes", sizes, '<button type="button" class="btn btn-primary btn-sm">SM</button>')}
{demo("Shapes", shapes, '<button type="button" class="btn btn-primary btn-pill">Pill</button>')}
{demo("With icons", icons, '<button type="button" class="btn btn-primary"><i class="bi bi-download"></i>Download</button>')}
{demo("States", states, '<button type="button" class="btn btn-primary is-loading">Save changes</button>',
      note="Press Save to see the loading state — the label stays in place so the button never resizes")}
""", title="Button system")}'''
