def task_list(head):
    tasks = [
        ("Ship the 4.2 canary to 100%", "ATL-120", "DR", "High", "danger", "Today", "In progress", "info", True),
        ("Rewrite the invoice totals calculation", "ATL-118", "IC", "High", "danger", "Tomorrow", "In progress", "info", False),
        ("Search latency postmortem", "OPS-19", "TV", "Medium", "warning", "Friday", "In review", "warning", False),
        ("Mobile table strategy for orders", "DS-38", "AB", "Medium", "warning", "12 Sep", "In progress", "info", False),
        ("Audit colour contrast in neon light", "DS-42", "AB", "Low", "", "18 Sep", "Backlog", "", False),
        ("Replace the legacy CSV export", "ATL-101", "TV", "Low", "", "24 Sep", "Backlog", "", False),
        ("Helix pricing proposal", "CRM-77", "MB", "Medium", "warning", "10 Sep", "In review", "warning", False),
        ("Reconcile invoice totals", "ATL-114", "IC", "High", "danger", "Done", "Done", "success", True),
        ("Nightly backup verification", "OPS-12", "SY", "Low", "", "Done", "Done", "success", True),
        ("Rotate production API key", "OPS-22", "DR", "High", "danger", "Done", "Done", "success", True),
    ]
    body = ""
    for title, ref, who, prio, ptone, due, st, stone, done in tasks:
        body += f'''<tr data-status="{st.lower().replace(' ', '-')}">
  {row_check(title)}
  <td data-sort="{title}">
    <div class="d-flex align-items-center gap-2">
      <input class="form-check-input" type="checkbox" {"checked" if done else ""}
             aria-label="Mark “{title}” complete">
      <span class="fw-medium{' u-muted' if done else ''}">{title}</span>
    </div>
  </td>
  <td class="p-2 u-mono">{ref}</td>
  <td class="p-3">{avatar(who, cls="avatar-xs")}</td>
  <td>{badge(prio, ptone)}</td>
  <td class="p-2 u-muted">{due}</td>
  <td>{status(st, stone)}</td>
</tr>'''

    return f'''{head("Task list", "The same board, as a list you can sort and filter.",
        actions=f'{btn("Board view", variant="outline-secondary", icon="bi-kanban", href="kanban.html")} '
                f'{btn("New task", icon="bi-plus-lg")}')}
{grid([
    metric("Open", "0", note="Assigned across the team", icon="bi-check2-square", count_to="342"),
    metric("Due this week", "0", delta="3 overdue", dir_="down", note="Needs attention",
           icon="bi-calendar-event", count_to="27"),
    metric("In review", "0", note="Waiting on a second pair of eyes", icon="bi-eye", count_to="15"),
    metric("Closed this sprint", "0", delta="18%", dir_="up", note="Ahead of last sprint",
           icon="bi-check-circle", count_to="112"),
], 4)}
<div class="mt-3 mt-xl-4">
{datatable(
    tid="tl", page_size=8, table_cls="table-hover t-priority",
    headers=[("Task", True, ""), ("Ref", True, "p-2"), ("Owner", False, "p-3"),
             ("Priority", True, ""), ("Due", True, "p-2"), ("Status", True, "")],
    body=body,
    filters=[("status", "All statuses",
              [("backlog", "Backlog"), ("in-progress", "In progress"),
               ("in-review", "In review"), ("done", "Done")])],
    bulk=[("assign", "Reassign", "outline-secondary"), ("delete", "Delete", "outline-danger")],
    empty_html=empty("bi-check2-circle", "No tasks match",
                     "Try a different filter, or clear the search."),
    caption="Tasks assigned across the team")}
</div>'''
