[app]
title = Weather App
package.name = weatherapp
package.domain = org.rahat
source.dir = .
source.include_exts = py,png,jpg,kv
version = 1.0
requirements = python3,kivy,requests,certifi
orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.archs = arm64-v8a
android.minapi = 23
android.api = 35

[buildozer]
log_level = 2
warn_on_root = 1
