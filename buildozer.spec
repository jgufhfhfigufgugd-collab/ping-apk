[app]

# (str) Title of your application
title = Ping Monitor

# (str) Package name
package.name = pingmonitor

# (str) Package domain (needed for android/ios packaging)
package.domain = org.example.pingmonitor

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all)
source.include_exts = py,png,jpg,kv,atlas

# (str) Application versioning (method 1)
version = 0.1

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,kivy

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (list) Supported orientations
# Valid options are: landscape, portrait, portrait-reverse, landscape-reverse
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT2_TO_PY

#
# OSX Specific
#

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
# (path) Indicate where to use audio/video recording, internet, etc
android.permissions = INTERNET

# (int) Target Android API, should be as high as possible.
android.api = 33

# (int) Minimum API your APK will support.
android.minapi = 21

# (str) Android NDK version to use
android.ndk = 27c

# (bool) Use --private data storage (True) or --dir public storage (False)
android.private_storage = True

# (str) Android NDK API to use. This is the minimum API you want your APP to support.
#android.ndk_api = 21

# (bool) Usesetup.py to configure/build (False for buildozer)
#android.use_setup_py = False

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (list) pattern to allow changing the python bundle location
#android.python_bundle_regex = ^(.*/)?([^/]*)$

# (int) overrides Android app theme
#android.apptheme = @android:style/Theme.NoTitleBar

# (list) Pattern to match files to copy into the package
#android.add_assets =

# (list) Pattern to match files to add as raw resources
#android.add_resources =

# (list) Gradle dependencies to add
#android.gradle_dependencies =

# (list) add java jars to ambiguities
#android.add_jars = foo.jar,bar.jar

# (list) add xml files to AndroidManifest.xml application
#android.add_xml_manifest =

# (list) Java classes to add to the application
#android.add_src =

# (list) Android application meta-data to set (key=value format)
#android.meta_data =

# (list) Android library project to add (will be passed to the
# project.properties automatically.)
#android.library_references =

# (list) Android shared libraries which will be added to AndroidManifest.xml
#android.add_libs_armeabi_v7a =
#android.add_libs_arm64_v8a =
#android.add_libs_x86 =
#android.add_libs_x86_64 =

# (bool) XML file to include in the android manifest
#android.manifest_xml =

# (bool) skip update of android manifest
#android.skip_update = False

# (bool) Copy libs instead of linking them
#android.copy_libs = 1

# (list) The Android archs to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a

# (bool) overrides AndroidX support
android.enable_androidx = True

# (bool) accept SDK license automatically, do not agree to this unless you read
# the license at https://developer.android.com/studio/terms
android.accept_sdk_license = True

# (str) Android logcat filters to use
#android.logcat_filters = *:S python:D

# (bool) Android additional build arguments
#android.add_aars =

# (list) Android app libraries to use
#android.gradle_repositories =

# (str) python-for-android branch to use, defaults to master
#p4a.branch = master

# (str) python-for-android specific commit to use
#p4a.commit = HEAD

# (str) python-for-android git clone directory (if empty, it will be automatically cloned from github)
#p4a.source_dir =

# (str) location for android sdk
#sdk.dir =

# (str) location for android ndk
#ndk.dir =

# (str) odex align
#android.odex = True

# (bool) enables Android auto backup feature (Android API >= 23)
android.allow_backup = True

# (str) XML file for backup rules
#android.backup_rules =

# (str) if True, then skip trying to update the Android sdk
#no-byte-compile-python = False

# (list) The Android archs to build for
# (deprecated, use android.archs)
#arch = arm64-v8a

#
# Python for android (p4a) specific
#

# (str) bootstrap to use for android builds
#p4a.bootstrap = sdl2

# (int) port number to specify an explicit port to use for kivent/sdl2
#p4a.port =

# (str) Control passing of --use-setup-py to p4a
#p4a.hook =

# (str) fold in any additional arguments to p4a
#p4a.extra_args =

#
# iOS specific
#

# (str) Path to a custom kivy-ios folder
#ios.kivy_ios_dir = ../kivy-ios
#ios.kivy_ios_branch = master

# (str) Name of the certificate to use for signing the debug version
#ios.codesign.debug = "iPhone Developer: <lastname> <firstname> (<hexstring>)"

# (str) Name of the certificate to use for signing the release version
#ios.codesign.release = %(ios.codesign.debug)s

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if run as root (not recommended)
warn_on_root = 1

# (str) Path to build artifact storage, relative to buildozer.spec
#build_dir = ./.buildozer

# (str) Path to build output (i.e. .apk, .aab) storage
#bin_dir = ./bin

#    -----------------------------------------------------------------------------
#    List as sections
#
#    BST files can copy these values to your project
#    -----------------------------------------------------------------------------

# (bool) Indicate if any file should be ignored during build
#ignore_spec = False

# (list) List of files to ignore
#ignore_list = tests,bin

# (list) List of patterns to ignore
#ignore_patterns =

# (bool) Try to recycle existing build artifacts (only for Android)
#recycle_build = False

# (bool) Make sure buildozer always gets the latest version of python-for-android
#update_p4a = False

# (bool) Check if android SDK is up to date
#check_update = False

# (bool) Do not use cache
#no_cache = False
