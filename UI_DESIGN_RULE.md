# UI Design Routing Rule
When the user asks to change app look, design, layout, buttons, or HUD:
1. Inspect existing files: theme.py, ui_cards.py, ui_hud.py, tech_screen.py, view_server.py.
2. Route UI/frontend tasks to the best available UI/design model via OmniRoute (fallback to current Claude model if offline).
3. Keep dark theme, responsive mobile layout for POCO M7 5G, and existing module names intact.
4. Output complete, copy-pasteable file updates and verify imports before committing.
