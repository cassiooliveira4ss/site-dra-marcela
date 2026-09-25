import re

with open('css/style.css', 'r') as f:
    content = f.read()

# Change the breakpoint 768px to 1024px for the nav part, or better, 
# just change the 768px to 1100px? No, 768px has other stuff (stats-grid, etc).
# Let's extract nav rules and put them in 1200px.

nav_rules = """
@media (max-width: 1200px) {
  .nav-menu {
    position: fixed;
    top: 72px;
    left: 0;
    width: 100%;
    background: rgba(6, 14, 23, 0.98);
    backdrop-filter: blur(20px);
    flex-direction: column;
    padding: 2.5rem 1.5rem;
    gap: 1.5rem;
    transform: translateY(-150%);
    opacity: 0;
    visibility: hidden;
    transition: var(--transition-smooth);
    border-bottom: 1px solid rgba(197, 168, 128, 0.2);
  }

  .nav-menu.open {
    transform: translateY(0);
    opacity: 1;
    visibility: visible;
  }

  .nav-toggle {
    display: block;
  }

  .nav-cta {
    display: none;
  }
}
"""

# Remove nav rules from 768px
content = re.sub(
    r'\.nav-menu \{.*?\.nav-cta \{\s*display: none;\s*\}', 
    '', 
    content, 
    flags=re.DOTALL
)

# Also need to fix empty lines or broken brackets if any, but regex above matches from .nav-menu to the end of .nav-cta block.
# Let's append the new breakpoint before the 1024px breakpoint or just at the end.
content = content + nav_rules

with open('css/style.css', 'w') as f:
    f.write(content)

