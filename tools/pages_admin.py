from parts import (avatar, badge, btn, card, chart, datatable, demo, empty, field,
                   gauge, grid, icon_btn, media_rows, metric, progress, ranked, row,
                   row_check, section, status, table, tabs, theme_swatches,
                   timeline, toolbar)


def users_list(head):
    people = [
        ("DR", "Dana Reyes", "dana@northwind.dev", "Owner", "active", "Dublin, IE"),
        ("MB", "Marcus Bell", "marcus@northwind.dev", "Admin", "active", "London, UK"),
        ("IC", "Ines Costa", "ines@northwind.dev", "Member", "active", "Lisbon, PT"),
        ("TV", "Tomás Vidal", "tomas@northwind.dev", "Member", "invited", "Madrid, ES"),
        ("AB", "Aoife Byrne", "aoife@northwind.dev", "Admin", "active", "Cork, IE"),
        ("PR", "Priya Raman", "priya@northwind.dev", "Member", "suspended", "Bengaluru, IN"),
        ("MK", "Mei Kwan", "mei@northwind.dev", "Admin", "active", "Singapore, SG"),
        ("SN", "Sofia Nunes", "sofia@northwind.dev", "Billing", "active", "Porto, PT"),
    ]
    tone = {"active": "success", "invited": "info", "suspended": "danger"}
    trs = "".join(f'''<tr data-status="{st}">
  {row_check(n)}
  <td data-sort="{n}"><div class="d-flex align-items-center gap-2">{avatar(i, cls="avatar-sm")}
    <span><span class="fw-medium d-block">{n}</span>
    <span class="u-subtle" style="font-size:var(--fs-xs)">{loc}</span></span></div></td>
  <td class="p-2"><a href="mailto:{e}">{e}</a></td>
  <td class="p-3">{badge(r, "primary" if r == "Owner" else "")}</td>
  <td>{status(st.capitalize(), tone[st])}</td>
  <td class="text-end">{icon_btn("bi-three-dots", "Actions for " + n, attrs='data-bs-toggle="dropdown"')}</td>
</tr>''' for i, n, e, r, st, loc in people)

    stats = grid([
        metric("Total members", "0", note="Across 3 workspaces", icon="bi-people", count_to="248"),
        metric("Active today", "0", note="Signed in within 24h", icon="bi-person-check", count_to="164"),
        metric("Pending invites", "0", note="Expire after 7 days", icon="bi-envelope-paper", count_to="12"),
        metric("Suspended", "0", note="No access", icon="bi-person-slash", count_to="4"),
    ], 4)

    return f'''{head("Users", "Everyone with access to this workspace.",
                     actions=f'{btn("Export", variant="outline-secondary", icon="bi-download")} {btn("Invite people", icon="bi-person-plus")}')}
{stats}
{datatable(
        tid="u", page_size=8,
        headers=[("Name", True, ""), ("Email", True, "p-2"), ("Role", True, "p-3"),
                 ("Status", True, ""), ("Actions", False, "text-end")],
        body=trs,
        filters=[("status", "All statuses",
                  [("active", "Active"), ("invited", "Invited"), ("suspended", "Suspended")])],
        bulk=[("export", "Export", "outline-secondary"), ("delete", "Remove", "outline-danger")],
        empty_html=empty("bi-people", "No people match", "Try a shorter search term."),
        caption="Workspace members")}
'''
