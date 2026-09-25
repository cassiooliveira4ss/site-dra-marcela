import re

with open('css/style.css', 'r') as f:
    content = f.read()

# 1. Variables
var_replace = """
  /* Layout Tokens (Skill) */
  --page-max: 160rem;          /* 2.560 px */
  --content-max: 96rem;        /* 1.536 px */
  --reading-max: 48rem;        /* 768 px */

  --gutter-min: 1rem;          /* 16 px */
  --gutter-max: 4rem;          /* 64 px */
  --gutter: clamp(var(--gutter-min), 3vw, var(--gutter-max));

  /* Fluid Spacing */
  --space-1: clamp(0.5rem, 0.4rem + 0.4vw, 0.75rem);
  --space-2: clamp(0.75rem, 0.6rem + 0.7vw, 1.25rem);
  --space-3: clamp(1rem, 0.8rem + 1vw, 1.75rem);
  --space-4: clamp(1.5rem, 1rem + 2vw, 3rem);
  --space-5: clamp(2rem, 1.25rem + 3vw, 5rem);

  /* Fluid Typography */
  --text-sm: clamp(0.875rem, 0.82rem + 0.2vw, 1rem);
  --text-base: clamp(1rem, 0.95rem + 0.25vw, 1.125rem);
  --text-lg: clamp(1.125rem, 1.02rem + 0.5vw, 1.5rem);
  --text-xl: clamp(1.5rem, 1.15rem + 1.5vw, 3rem);
  --text-hero: clamp(2rem, 1.25rem + 3vw, 4.5rem);
}
"""
content = content.replace("  --radius-full: 9999px;\n}", "  --radius-full: 9999px;\n" + var_replace)

# 2. Body and html overflow
content = content.replace(
"""html {
  scroll-behavior: smooth;
  font-size: 16px;
  -webkit-text-size-adjust: 100%;
}""",
"""html, body {
  overflow-x: clip;
}

html {
  scroll-behavior: smooth;
  font-size: 16px;
  -webkit-text-size-adjust: 100%;
}"""
)

content = content.replace("  overflow-x: hidden;\n", "  min-width: 20rem;\n")

# 3. Containers
content = content.replace(
""".container {
  width: 100%;
  max-width: 1240px;
  margin: 0 auto;
  padding: 0 1.5rem;
}""",
""".page-shell {
  inline-size: min(100%, var(--page-max));
  margin-inline: auto;
}

.container {
  inline-size: min(calc(100% - (var(--gutter) * 2)), var(--content-max));
  margin-inline: auto;
}

.reading-content {
  inline-size: min(calc(100% - (var(--gutter) * 2)), var(--reading-max));
  margin-inline: auto;
}"""
)

# 4. Navbar wrapping
content = content.replace("  font-weight: 500;\n}", "  font-weight: 500;\n  white-space: nowrap;\n}")
content = content.replace("  padding: 0.4rem 0;\n}", "  padding: 0.4rem 0;\n  white-space: nowrap;\n}")

# 5. Media Queries for the Hamburger menu
match = re.search(r'(@media \(max-width: 768px\) \{.*?)(  \.nav-menu \{.*?  \.nav-cta \{\s*display: none;\s*\})(.*)', content, re.DOTALL)
if match:
    prefix = content[:match.start()]
    media_start = match.group(1)
    nav_block = match.group(2)
    rest = match.group(3)
    
    new_media = f"""
@media (max-width: 1200px) {{
{nav_block}
}}
"""
    content = prefix + media_start + rest + new_media

with open('css/style.css', 'w') as f:
    f.write(content)

