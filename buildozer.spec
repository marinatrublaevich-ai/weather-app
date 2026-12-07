[app]
title = MyWeather
package.name = myweather
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,requests
orientation = portrait
fullscreen = 0
android.permissions = INTERNET

# ЖЕСТКАЯ ПРИВЯЗКА К СТАБИЛЬНЫМ ВЕРСИЯМ, ЧТОБЫ ОН НЕ ИСКАЛ ВСЯКИЙ МУСОР:
android.archs = arm64-v8a
android.accept_sdk_license = True
android.api = 33
android.minapi = 21
android.build_tools_version = 34.0.0
