# Agrega los permisos que necesitan las alarmas y la cámara al AndroidManifest
p = 'android/app/src/main/AndroidManifest.xml'
s = open(p, encoding='utf-8').read()
permisos = [
    'android.permission.POST_NOTIFICATIONS',
    'android.permission.SCHEDULE_EXACT_ALARM',
    'android.permission.USE_EXACT_ALARM',
    'android.permission.RECEIVE_BOOT_COMPLETED',
    'android.permission.VIBRATE',
    'android.permission.WAKE_LOCK',
    'android.permission.CAMERA',
]
bloque = ''
for perm in permisos:
    if perm not in s:
        bloque += '    <uses-permission android:name="%s" />\n' % perm
bloque += '    <uses-feature android:name="android.hardware.camera" android:required="false" />\n'
assert '<application' in s
s = s.replace('<application', bloque + '    <application', 1)
open(p, 'w', encoding='utf-8').write(s)
print('Permisos agregados')
