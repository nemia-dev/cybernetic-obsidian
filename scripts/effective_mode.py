"""Compile CSS selectors with a single effective scheme, preserving specificity.
Native Obsidian mode remains intact; :where gates add no specificity.
"""
import re
import tinycss2 as css
DARKS=('default','netrunner','arasaka','militech','cyber-goth','ghost','amber-terminal','white-protocol','custom')
# Explicit protocol takes precedence. With neither explicit class, native mode wins.
# Retain a v0.10.1 saved light choice until the new Protocol control is used.
LEGACY_LIGHT=','.join('.cn-scheme-light-'+x for x in ('titanium','silver','arctic','custom'))
D='.cn-protocol-dark'
L='.cn-protocol-light'
LEGACY=f':is({LEGACY_LIGHT}):where(:not(.cn-protocol-follow,{D},{L}))'
DARK=f':is({D},.theme-dark:where(:not({L},{LEGACY})))'
LIGHT=f':is({L}:where(:not({D})),.theme-light:where(:not({D})),{LEGACY})'

def selector(s):
    return re.sub(r'\.theme-(dark|light)\b',lambda m:DARK if m[1]=='dark' else LIGHT,s)

def compile_modes(text):
    def walk(rules):
        for r in rules:
            if r.type=='qualified-rule':
                pre=css.serialize(r.prelude)
                if '.theme-' in pre or '.cn-light-' in pre:
                    r.prelude=css.parse_component_value_list(selector(pre))
            elif r.type=='at-rule' and r.content is not None and r.lower_at_keyword in ('media','supports','layer','container'):
                r.content=css.parse_component_value_list(css.serialize(walk(css.parse_rule_list(r.content))))
        return rules
    result=css.serialize(walk(css.parse_stylesheet(text)))
    # Native variables used outside Cybernetic's own mappings, only when modes disagree.
    result+='\n/* Native compatibility bridge for explicit opposite-mode presets. */\n'
    result+=f'''body.theme-dark:where(:is({LIGHT})) {{
      color-scheme: light;
      --color-base-00:var(--cn-light-workspace); --color-base-05:var(--cn-light-sidebar);
      --color-base-10:var(--cn-light-sidebar); --color-base-20:var(--cn-light-surface);
      --color-base-25:var(--cn-light-raised); --color-base-30:var(--cn-light-border);
      --color-base-35:var(--cn-light-border); --color-base-40:var(--cn-light-muted);
      --color-base-50:var(--cn-light-muted); --color-base-60:var(--cn-light-muted);
      --color-base-70:var(--cn-light-ink); --color-base-100:var(--cn-light-ink);
      --background-modifier-form-field:var(--cn-light-surface); --text-on-accent:var(--cn-light-on-accent);
    }}
    body.theme-light:where(:is({DARK})) {{
      color-scheme: dark;
      --color-base-00:var(--cybr-no0); --color-base-05:var(--cybr-no1); --color-base-10:var(--cybr-no1);
      --color-base-20:var(--cybr-no2); --color-base-25:var(--cn-ui-raised,#101b24);
      --color-base-30:var(--cn-ui-border,#26434d); --color-base-35:var(--cn-ui-border,#26434d);
      --color-base-40:#52606b; --color-base-50:#77838e; --color-base-60:#9aa8b6;
      --color-base-70:#b7c1cc; --color-base-100:#d5d9e2;
      --background-modifier-form-field:var(--cn-ui-field,#10252d);
    }}\n'''
    return result
