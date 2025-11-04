import os
import sqlite3
import subprocess

# Kill KakaoTalk
print('Killing KakaoTalk...', end='')

subprocess.run([
    'taskkill',
    '/f',
    '/im',
    'KakaoTalk.exe',
    '/t'
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

print('done.')

local_appdata_dir = os.environ.get('LocalAppData')
kakao_users_dir = os.path.join(local_appdata_dir, 'Kakao', 'KakaoTalk', 'users')
users_dir_list = [ f.path for f in os.scandir(kakao_users_dir) if f.is_dir() ]

for user_dir in users_dir_list:

    print(f'Resetting locations variables for user {os.path.basename(user_dir)}...')

    db_path = os.path.join(user_dir, 'chatWindowUi.db')
    ini_path = os.path.join(user_dir, 'user_pref.ini')

    # Reset chatWindowUi DB
    print('  - Resetting chatWindowUi.db...', end='')

    con = sqlite3.connect(db_path)
    cur = con.cursor()

    update_query = '''
        DELETE
        FROM chatWindowUi
    '''

    cur.execute(update_query)
    con.commit()

    print('done.')

    # Remove lines from INI
    print('  - Resetting user_pref.ini...', end='')

    lines_to_filter = [
        'photo_wnd_size',
        'main_wnd_last_pos_v2',
        'emoticon_wnd_size',
        'emoticon_title_wnd_height',
        'emoticon_keywords_view_height',
        'filedialog_path',
        'memo_wnd_size'
    ]

    with open(ini_path, 'r', encoding='utf8') as f:
        lines = f.readlines()

    lines_new = [line for line in lines if not any(f in line for f in lines_to_filter)]

    with open(ini_path, 'w', encoding='utf8') as f:
        f.writelines(lines_new)

    print('done.')

# Relaunch KakaoTalk
print('Relaunching KakaoTalk...', end='')

program_files_dir = os.environ.get('ProgramFiles')
kakaotalk_dir = os.path.join(program_files_dir, 'Kakao', 'KakaoTalk')
kakaotalk_path = os.path.join(kakaotalk_dir, 'KakaoTalk.exe')

subprocess.Popen(kakaotalk_path)

print('done.')