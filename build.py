import os
import urllib.request
import zipfile
from PIL import Image, ImageDraw

os.makedirs("app/src/main/java/com/rkdpro/app", exist_ok=True)
os.makedirs("app/src/main/res/mipmap-xxxhdpi", exist_ok=True)

img = Image.new("RGB", (512, 512), color="#0B0E14")
d = ImageDraw.Draw(img)
d.rounded_rectangle([20, 20, 492, 492], radius=90, outline="#00D09C", width=18)
d.text((150, 175), "RKD", fill="#FFFFFF")
d.text((195, 290), "PRO", fill="#00D09C")
img.save("app/src/main/res/mipmap-xxxhdpi/ic_launcher.png")

ns = "http://android.com"
manifest = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    f'<manifest xmlns:android="{ns}">\n'
    '    <uses-permission android:name="android.permission.INTERNET" />\n'
    '    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />\n'
    '    <application android:label="RKD Pro" android:icon="@mipmap/ic_launcher" '
    'android:usesCleartextTraffic="true" android:theme="@android:style/Theme.NoTitleBar">\n'
    '        <activity android:name=".MainActivity" android:exported="true" '
    'android:configChanges="orientation|screenSize|keyboardHidden">\n'
    '            <intent-filter>\n'
    '                <action android:name="android.intent.action.MAIN" />\n'
    '                <category android:name="android.intent.category.LAUNCHER" />\n'
    '            </intent-filter>\n'
    '        </activity>\n'
    '    </application>\n'
    '</manifest>\n'
)

app_url = "https://streamlit.app"
java_code = (
    "package com.rkdpro.app;\n"
    "import android.app.Activity;\n"
    "import android.os.Bundle;\n"
    "import android.webkit.WebSettings;\n"
    "import android.webkit.WebView;\n"
    "import android.webkit.WebViewClient;\n"
    "public class MainActivity extends Activity {\n"
    "    private WebView webView;\n"
    "    @Override\n"
    "    protected void onCreate(Bundle savedInstanceState) {\n"
    "        super.onCreate(savedInstanceState);\n"
    "        webView = new WebView(this);\n"
    "        WebSettings s = webView.getSettings();\n"
    "        s.setJavaScriptEnabled(true);\n"
    "        s.setDomStorageEnabled(true);\n"
    "        s.setDatabaseEnabled(true);\n"
    "        webView.setWebViewClient(new WebViewClient());\n"
    "        setContentView(webView);\n"
    f'        webView.loadUrl("{app_url}");\n'
    "    }\n"
    "    @Override\n"
    "    public void onBackPressed() {\n"
    "        if (webView.canGoBack()) { webView.goBack(); } else { super.onBackPressed(); }\n"
    "    }\n"
    "}\n"
)

root_gradle = (
    "buildscript {\n"
    "    repositories { google(); mavenCentral() }\n"
    '    dependencies { classpath "com.android.tools.build:gradle:8.2.2" }\n'
    "}\n"
    "allprojects {\n"
    "    repositories { google(); mavenCentral() }\n"
    "}\n"
)

app_gradle = (
    'plugins { id "com.android.application" }\n'
    "android {\n"
    '    namespace "com.rkdpro.app"\n'
    "    compileSdk 34\n"
    "    defaultConfig {\n"
    '        applicationId "com.rkdpro.app"\n'
    "        minSdk 21\n"
    "        targetSdk 34\n"
    "        versionCode 1\n"
    '        versionName "1.0"\n'
    "    }\n"
    "}\n"
)

open("app/src/main/AndroidManifest.xml", "w").write(manifest)
open("app/src/main/java/com/rkdpro/app/MainActivity.java", "w").write(java_code)
open("settings.gradle", "w").write('rootProject.name = "RKDPro"\ninclude ":app"\n')
open("build.gradle", "w").write(root_gradle)
open("app/build.gradle", "w").write(app_gradle)

g_url = "https://gradle.org"
urllib.request.urlretrieve(g_url, "gradle.zip")
with zipfile.ZipFile("gradle.zip", "r") as z:
    z.extractall(".")
