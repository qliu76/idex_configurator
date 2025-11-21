# -*- mode: python ; coding: utf-8 -*-
# pyinstaller idex_configurator.spec

a = Analysis(
    ['C:/Users/qliu/Desktop/Python/idex_configurator/src/main.py'],
    pathex=[],
    binaries=[],
    datas=[('C:/Users/qliu/Desktop/Python/idex_configurator/src', 'src/')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

splash = Splash('C:/Users/qliu/Desktop/Python/idex_configurator/src/view/splash.png',
    binaries=a.binaries,
    datas=a.datas,
)

exe = EXE(
    pyz,
    splash,
    splash.binaries,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='idex_configurator -V2.10',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    icon='C:/Users/qliu/Desktop/Python/idex_configurator/src/view/icon.ico',
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
