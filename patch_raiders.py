import io

def read(p):
    with io.open(p, 'r', encoding='utf-8-sig') as f:
        return f.read()

def write_bom(p, text):
    data = text.encode('utf-8')
    if not p.endswith('.yml'):
        data = b'\xef\xbb\xbf' + data
    with open(p, 'wb') as f:
        f.write(data)

# ---------- 1. culture_groups ----------
cg_path = 'OWB/in_game/common/culture_groups/fallout_culture_groups.txt'
cg = read(cg_path)
if 'raider_group' not in cg:
    cg = cg.rstrip('\n') + '\n\nraider_group = {\n}\n'
write_bom(cg_path, cg)

# ---------- 2. cultures ----------
cu_path = 'OWB/in_game/common/cultures/fallout_cultures.txt'
cu = read(cu_path)
addition = '''
# Рейдеры Калифорнии (Война с рейдерами). Группа культур: raider_group.
viper_culture = {
\tlanguage = wasteland_english_language

\tcolor = rgb { 60 120 60 }

\ttags = { native_american_tag north_american_gfx american_gfx }

\topinions = {
\t}
\tculture_groups = {
\t\traider_group
\t}
}

jackal_culture = {
\tlanguage = wasteland_english_language

\tcolor = rgb { 150 110 50 }

\ttags = { native_american_tag north_american_gfx american_gfx }

\topinions = {
\t}
\tculture_groups = {
\t\traider_group
\t}
}

khan_culture = {
\tlanguage = wasteland_english_language

\tcolor = rgb { 140 50 45 }

\ttags = { native_american_tag north_american_gfx american_gfx }

\topinions = {
\t}
\tculture_groups = {
\t\traider_group
\t}
}
'''
if 'viper_culture' not in cu:
    cu = cu.rstrip('\n') + '\n' + addition
write_bom(cu_path, cu)

print('cultures done')
