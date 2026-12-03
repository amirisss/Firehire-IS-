# FireHire: installable web app + Android APK
1. Create a free GitHub repo and upload ALL files of this folder (keep the .github folder).
2. Repo Settings > Pages > Source: "GitHub Actions".
3. Actions tab > "Build APK and website" > Run workflow (about 5 min).
Result: your website link (https://<user>.github.io/<repo>/) works on phone and desktop. Open it once online, then use
"Install app / Add to Home screen". On Android that page also shows a "Download Android app (APK)" button.
The APK is also under the finished run > Artifacts > FireHire-apk.
Update later: replace web/index.html and run the workflow again. Android Studio: run `python tools/localize.py app/src/main/assets` first.
Data lives in each device's browser/app: use Export Backup.
