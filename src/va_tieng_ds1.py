# -*- coding: utf-8 -*-
"""va_tieng_ds1.py [--tra]  - Dead Space 1 (ds1-nx ban sua chuong 3, commit d8acf12) mat tieng trong game.
Nguyen nhan: ban sua chuong 3 doi ten Lua SetWatch/GetWatch/ClearWatch -> "type" luc intern. Nhung chinh script
aud_utils.lua cua game DINH NGHIA hai ham global SetWatch, ClearWatch -> ghi de ham type() cua Lua, type() luon tra nil ->
moi callback hen gio (gTimerRegistry: type(cb) == 'function') khong chay -> cac mix am thanh khong duoc ap -> im lang.
Sua: khong doi 3 ten do nua; SetWatchValue/ClearWatchValue/GetWatchValue -> tostring (ham co san, nhan moi tham so);
tat phep thay byte 0034 trong file (GetSwarmCount) vi moi chuoi deu qua cho intern."""
import os, sys, shutil
G = os.path.expanduser('~/ds_nx/ds1-nx/')
A = G + 'ds1/src/ds1_exit_diagnostico.cpp'; B = G + 'sdk/src/filesystem/devices/host_path_file.cpp'
def doi(p, cap):
    b = p + '.goc_tieng'
    if '--tra' in sys.argv:
        if os.path.exists(b): shutil.copy(b, p); os.utime(p); os.remove(b); print('da tra', p)
        return
    s = open(p, encoding='utf-8').read()
    if os.path.exists(b): print('da va roi', p); return
    for x, y in cap:
        assert s.count(x) == 1, (p, s.count(x), x)
        s = s.replace(x, y)
    shutil.copy(p, b); open(p, 'w', encoding='utf-8', newline='\n').write(s); print('da va', p)
doi(A, [('''          {"SetWatchValue", "GetSwarmCount"}, {"ClearWatchValue", "GetSwarmCount"},
          {"GetWatchValue", "GetSwarmCount"}, {"SetWatch", "type"},
          {"GetWatch", "type"},               {"ClearWatch", "type"},
''', '''          // Not SetWatch / ClearWatch: aud_utils.lua DEFINES them as globals, so renaming them to "type" replaced
          // Lua's type() (always nil after that), no timer callback ran and the game had no sound past the menu.
          {"SetWatchValue", "tostring"}, {"ClearWatchValue", "tostring"}, {"GetWatchValue", "tostring"},
''')])
doi(B, [('if (estado == X_STATUS_SUCCESS && out_bytes_read && !buffer.empty() && entry() &&',
         'if (false && estado == X_STATUS_SUCCESS && out_bytes_read && !buffer.empty() && entry() &&')])
