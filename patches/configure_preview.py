"""Give temporary-key builds their own Android application ID and launcher label."""
from pathlib import Path


def replace_once(file, old, new):
    path = Path(file)
    text = path.read_text()
    if text.count(old) != 1:
        raise SystemExit(f"Preview anchor mismatch in {path}: {old!r}")
    path.write_text(text.replace(old, new))


# TravelActivity has a fully qualified name. Its Java namespace and JNI
# bindings must stay unchanged when the application ID changes.
replace_once("android/AndroidManifest.xml", 'package="ru.dvestolitsy.travel"',
             'package="ru.dvestolitsy.travel.passport"')
replace_once("android/res/values/style.xml", 'name="app_name">Две столицы<',
             'name="app_name">Две столицы · Паспорт<')
replace_once("android/build.py", "package: name='ru.dvestolitsy.travel'",
             "package: name='ru.dvestolitsy.travel.passport'")
