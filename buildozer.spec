[app]
# (str) Title of your application
title = Currency Converter Pro

# (str) Package name
package.name = currencyconverter

# (str) Package domain (needed for android packaging)
package.domain = org.topdev.converter

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,mp3,json

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
# أضفت لك كل المكتبات التي يحتاجها كودك ليعمل بدون خروج مفاجئ
requirements = python3,kivy==2.2.1,requests,urllib3,charset-normalizer,idna,kivmob,android

# (str) Supported orientations
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET, ACCESS_NETWORK_STATE

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (str) Android logcat filters to use
android.logcat_filters = *:S python:D

# (str) The Android arch to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a, armeabi-v7a

# (list) Android additionnal libraries to copy into libs/armeabi
android.gradle_dependencies = 'com.google.android.gms:play-services-ads:22.0.0'

# (list) Android meta-data to set (needed for AdMob)
# هذا هو المعرف الخاص بتطبيقك الذي وضعته أنت في الكود
android.meta_data = com.google.android.gms.ads.APPLICATION_ID=ca-app-pub-3896006690470878~2043942153

[buildozer]
# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = False, 1 = True)
warn_on_root = 1
