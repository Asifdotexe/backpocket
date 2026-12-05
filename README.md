<div align="center">

<img src="https://raw.githubusercontent.com/Asifdotexe/backpocket/main/assets/backpocket.png" alt="backpocket logo" width="180" />

# backpocket

> Some scripts that I'd like to keep in my backpocket

</div>

---

The big idea behind this repository is to just house some scripts or instructions that could be useful for me in the sense of
- project development
- redundant chores

or other usecases that I haven't currently thought of.

---

### Quick Start (No Install)

Run `backpocket` on demand without installing it globally:

```bash
# Using uv
uvx backpocket init --research --paper 2023-dlinear

# Or using pipx
pipx run backpocket init --research --paper 2023-dlinear
```

---

### Script index

1. **[Disk Cleanup](src/backpocket/commands/cleanup.py)**
   > This script enables me to just clear out the developer caches after a major project or sometimes every so often, helps me clean back some space on my drives.
2. **[Project Init](src/backpocket/commands/init.py)**
   > This script is an additive, and non-destructive project scaffolder to set up standardized directories, development tooling, and boilerplate for the random project I create every friday.
