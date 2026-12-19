from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import subprocess
apk=Path('release/TwoCapitals-Android-arm64.apk')
assert apk.is_file(), 'APK missing'
with ZipFile(apk) as z:
    names=set(z.namelist())
    required=['lib/arm64-v8a/libmain.so','lib/arm64-v8a/liboryon.so',
              'assets/data/guide.dvg','assets/data/world.dwm']
    for name in required:
        assert name in names, 'Missing APK member: '+name
        b=z.read(name)
        print('APK_MEMBER',name,'BYTES',len(b),'SHA256',sha256(b).hexdigest(),flush=True)
    native=z.read('lib/arm64-v8a/libmain.so')+z.read('lib/arm64-v8a/liboryon.so')
    # UTF-8 string presence proves a native executable includes feature UI labels.
    expected={
       'airline_catalog': 'Каталог авиакомпаний (справочно)',
       'ticket_classes': 'Класс билета:',
       'm10_express': 'Междугородний экспресс Москва',
       'taxi_tiers': 'Тариф такси:',
       'foreign_exchange': 'Обмен выполнен.',
    }
    for feature,label in expected.items():
        present=label.encode('utf-8') in native
        print('NATIVE_FEATURE',feature,'PRESENT' if present else 'MISSING',flush=True)
        if not present:raise SystemExit('NATIVE_FEATURE_MISSING '+feature)
    print('APK_SHA256',sha256(apk.read_bytes()).hexdigest(),flush=True)
print('NATIVE_FEATURE_AUDIT_PASS',flush=True)
