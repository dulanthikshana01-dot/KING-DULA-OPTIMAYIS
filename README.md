# KING DULA OPTIMAYIS — GitHub එකෙන් නැවත build කිරීම

මෙම repository එකෙන් අපි අන්තිමට සකස් කළ **KING DULA OPTIMAYIS** Android app එක නැවත build කළ හැකියි. Original APK එක, වෙනස්කම් කළ code, නිල් banner එක, කොළ app icon එක සහ අවශ්‍ය Android build tools ගොනු දෙකක ඇතුළත් කර ඇත.

| ගොනුව | භාවිතය |
|---|---|
| `project.zip` | Original APK, artwork, source overlays, build/verify scripts |
| `toolchain.zip` | Apktool 3.0.3 සහ අවශ්‍ය Android Build Tools 36.0.0 ගොනු |
| `bootstrap.py` | ZIP දෙකේ checksums පරීක්ෂා කර build project එක සූදානම් කිරීම |
| `bundle-manifest.json` | ZIP දෙක සඳහා byte sizes සහ SHA-256 values |
| `.github/workflows/build-apk.yml` | GitHub Actions workflow එක |
| `WORKFLOW_FOR_MOBILE.txt` | Phone එකෙන් workflow file එක හදන විට copy කිරීමට එම YAML එකම |

## 1. Repository එකට ගොනු දාන්න

GitHub එකේ **Private repository** එකක් හදාගන්න. උදාහරණ නම: `KING-DULA-OPTIMAYIS`.

Recovery ZIP එක extract කර **GITHUB_UPLOAD folder එක ඇතුළේ තිබෙන ගොනු repository එකේ root එකට** upload කරන්න. `project.zip` සහ `toolchain.zip` මේ ආකාරයෙන්ම upload කරන්න; workflow එක ඒවා extract කරයි. සියලුම upload කරන තනි ගොනු GitHub browser upload සීමාව වන 25 MiB ට අඩුය.

Phone එකෙන් upload කරන විට පහත ගොනු තෝරන්න:

- `project.zip`
- `toolchain.zip`
- `bootstrap.py`
- `bundle-manifest.json`
- `README.md`
- `WORKFLOW_FOR_MOBILE.txt`

GitHub පිටුවේ **Add file → Upload files** භාවිත කර upload එක අවසන් කර **Commit changes** කරන්න. Default branch එක `main` නම් එයට ගොනු එකතු කරන්න.

**PRIVATE_SIGNING_BACKUP folder එක ඔබගේ පෞද්ගලික backup එකයි. එහි ගොනු repository එකට upload නොකරන්න.** Signing values පහත Secrets පියවරෙන් එකතු කරන්න.

## 2. Workflow file එක තිබෙන බව බලන්න

Repository එකේ මෙම path එක තිබිය යුතුයි:

```text
.github/workflows/build-apk.yml
```

`.github` folder එක phone එකේ නොපෙනේ නම්, GitHub තුළ **Add file → Create new file** තෝරන්න. Filename තැන ඉහත සම්පූර්ණ path එක ලියන්න. `WORKFLOW_FOR_MOBILE.txt` ගොනුවේ සම්පූර්ණ text එක copy කර editor එකට paste කර commit කරන්න. මේ file එක repository එකේ default branch එකට ඇතුළත් විය යුතුයි.

## 3. Signing Secrets දෙක එකතු කරන්න

Repository එකේ **Settings → Secrets and variables → Actions → Secrets → New repository secret** යන්න.

| Secret name — මේ නමම දාන්න | Secret value — backup එකෙන් copy කරන text |
|---|---|
| `KING_DULA_KEYSTORE_BASE64` | `PRIVATE_SIGNING_BACKUP/KING_DULA_KEYSTORE_BASE64.txt` ගොනුවේ සම්පූර්ණ text එක |
| `KING_DULA_KEYSTORE_PASSWORD` | `PRIVATE_SIGNING_BACKUP/KING_DULA_KEYSTORE_PASSWORD.txt` ගොනුවේ සම්පූර්ණ text එක |

එක් Secret එකකට එහි නම සහ value දමා **Add secret** කරන්න. Filename එක value ලෙස ලියන්න එපා; text ගොනුවේ අන්තර්ගතය copy කරන්න. `Variables` වෙනුවට `Secrets` තෝරන්න.

මේවා දැනට install කර ඇති custom APK එකට භාවිත කළ signing key එකමයි. Workflow එක එම certificate එකට ගැළපෙන බව පරීක්ෂා කරයි. Secret එකක් අඩු නම් හෝ වෙනත් key එකක් නම් build එක නිවැරදි error එකක් සමඟ නවතී.

## 4. APK එක build කරන්න

**Actions → Build KING DULA OPTIMAYIS APK → Run workflow → main → Run workflow** යන්න.

Build එක ක්‍රියාත්මක වන තුරු රැඳී සිටින්න. එය Java 21/Python 3.12 සූදානම් කර, ගොනු verify කර, original APK එක decode කර, අපේ වෙනස්කම් යොදා, එකම key එකෙන් sign කර නැවත verify කරයි.

## 5. APK එක download කරන්න

කොළ පාට සාර්ථක run එක open කර **Artifacts** යටතේ **KING_DULA_OPTIMAYIS_APK** ඔබන්න. ලැබෙන ZIP එක extract කළ විට පහත ගොනු තිබේ:

- `KING_DULA_OPTIMAYIS_Fixed_Banner_Logo.apk`
- `SHA256SUMS.txt`
- `verification.json`
- `signature-verification.txt`

APK එක open කර install/update කරන්න. Workflow artifact එකේ retention දින 30 ලෙස සකසා ඇත. නැවත අවශ්‍ය විට workflow එක run කර අලුත් artifact එකක් ගත හැකියි. Recovery ZIP එකත් පෞද්ගලික signing backup එකත් තබාගන්න.

## Build එකෙන් ලැබෙන app එක

- නම: **KING DULA OPTIMAYIS**.
- Welcome notice එක app data තබාගෙන සිටින අතර පළමු වරට පමණයි.
- නිල් Running-card banner එක ස්ථිරයි; වෙනස් කිරීම/position/remove settings ඉවත් කර ඇත.
- කොළ KING DULA artwork එක launcher/splash icon ලෙස යොදා ඇත.
- WhatsApp support සහ ඔබේ KING DULA 2M YouTube links තිබේ.
- Home Learn card එක ඉවත් කර ඇත; app-release update check/notice නවතා ඇත.
- Package ID, native libraries, Android permissions සහ custom signing identity රැකේ.

## පරීක්ෂාව සහ සීමාව

මෙම recovery bundles අලුත් directory එකකට extract කර මුල සිට build කිරීම සාර්ථකව පරීක්ෂා කළා. නැවත සෑදූ APK එකේ සියලු ZIP entry payloads කලින් දුන් අවසාන APK එකට byte-for-byte ගැළපුණා. Signing certificate එකත් ගැළපුණා. මෙහි GitHub-hosted run එකක් හෝ Android phone එකක execution test එකක් සිදු කර නැහැ.

Build කරන වේලාවට අනුව ZIP metadata/signature bytes වෙනස් විය හැකි නිසා සම්පූර්ණ APK file hash එක හැම build එකකම එකම විය යුතු නැහැ. Workflow එක සෑම build එකකම එහි checksum එක සහ public verification report එක නිපදවයි.

## Error එකක් ආවොත්

| පෙන්වන දේ | කළ යුතු දේ |
|---|---|
| `Run workflow` පෙනෙන්නේ නැහැ | `.github/workflows/build-apk.yml` default branch එකේ තිබේද බලන්න. |
| `Upload this required file beside bootstrap.py` | `project.zip`, `toolchain.zip` සහ `bundle-manifest.json` root එකට upload කර තිබේද බලන්න. |
| `Incomplete or modified archive` | Recovery ZIP එකේ තිබෙන මුල් ZIP ගොනුව නැවත upload කරන්න. |
| `Add the required repository secrets` | Secret names දෙක සහ ඒවායේ values බලන්න. |
| `Signing key validation failed` | සම්පූර්ණ Base64 text එක සහ නිවැරදි password text එක paste කළාද බලන්න. |

## Official reference links

- Upload files: https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository
- Create a workflow path: https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files
- Repository secrets: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets
- Run workflow: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow
- Download artifacts: https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts

The workflow uses full official action commit IDs. Java 21 and Python 3.12 may
receive compatible patch updates. Android tool versions and their input hashes
are bundled and pinned. The tools retain their original notices and attribution.
