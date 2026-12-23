[app]
title = Tactical Neural Matrix
package.name = tacticalneuralmatrix
package.domain = org.tdn
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,ttf,txt
source.exclude_dirs = .git,.github,__pycache__,docs,tests
version = 5.7.0
requirements = python3,kivy==2.3.0,requests==2.31.0,urllib3==1.26.18,idna,charset-normalizer,certifi,pyjnius,android
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,RECORD_AUDIO
android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = False
android.sdk_path =
android.ndk_path =
p4a.branch = v2024.01.21

[buildozer]
log_level = 2
warn_on_root = 0
