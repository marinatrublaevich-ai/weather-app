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

# ИСПОЛЬЗУЕМ СТАБИЛЬНЫЕ ВЕРСИИ
android.api = 33
android.minapi = 21
android.build_tools_version = 33.0.2
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
