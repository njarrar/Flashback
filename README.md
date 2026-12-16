# Flashback

**See what this day looked like, every year.**

Flashback is an iPhone and Android app that opens on today's date and shows the
photos you took on this same day in past years, one year at a time. Pick any other
day from a calendar, keep the best shots in Favorites, and gather photos into albums
you can share.

Both apps are fully native: Swift and SwiftUI on iPhone, Kotlin and Jetpack Compose
on Android. They read photos from the phone's own library only, and nothing leaves
the phone.

<table>
  <tr>
    <th>Today</th>
    <th>Pick a day</th>
    <th>Photo viewer</th>
  </tr>
  <tr>
    <td><img src="docs/screenshots/ios/today.png" width="240" alt="Today screen on iPhone: years with photos from this date, newest first"></td>
    <td><img src="docs/screenshots/ios/calendar.png" width="240" alt="Calendar sheet on iPhone, with a tiny photo on each day that has some"></td>
    <td><img src="docs/screenshots/ios/viewer.png" width="240" alt="Full-screen photo viewer on iPhone with a filmstrip and heart, share and album buttons"></td>
  </tr>
  <tr>
    <th>Favorites</th>
    <th>An album</th>
    <th>First launch</th>
  </tr>
  <tr>
    <td><img src="docs/screenshots/ios/favorites.png" width="240" alt="Favorites tab on iPhone"></td>
    <td><img src="docs/screenshots/ios/album.png" width="240" alt="An album on iPhone with Share album button"></td>
    <td><img src="docs/screenshots/ios/1-welcome.png" width="240" alt="Welcome screen on iPhone"></td>
  </tr>
</table>

### On Android

<table>
  <tr>
    <td><img src="docs/screenshots/android/today.png" width="200" alt="Today screen on Android"></td>
    <td><img src="docs/screenshots/android/calendar.png" width="200" alt="Date picker dialog on Android"></td>
    <td><img src="docs/screenshots/android/viewer.png" width="200" alt="Photo viewer on Android"></td>
    <td><img src="docs/screenshots/android/album.png" width="200" alt="An album on Android"></td>
  </tr>
</table>

### In Arabic

The whole app turns right to left, with an Arabic font and Arabic month names.

<table>
  <tr>
    <th>iPhone: Today</th>
    <th>iPhone: Pick a day</th>
    <th>iPhone: First launch</th>
  </tr>
  <tr>
    <td><img src="docs/screenshots/ios/ar-today.png" width="240" alt="Today screen on iPhone in Arabic, laid out right to left"></td>
    <td><img src="docs/screenshots/ios/ar-calendar.png" width="240" alt="Calendar sheet on iPhone in Arabic, with the first day on the right"></td>
    <td><img src="docs/screenshots/ios/ar-1-welcome.png" width="240" alt="Welcome screen on iPhone in Arabic"></td>
  </tr>
  <tr>
    <th>iPhone: Photo viewer</th>
    <th>iPhone: Favorites</th>
    <th>iPhone: An album</th>
  </tr>
  <tr>
    <td><img src="docs/screenshots/ios/ar-viewer.png" width="240" alt="Photo viewer on iPhone in Arabic"></td>
    <td><img src="docs/screenshots/ios/ar-favorites.png" width="240" alt="Favorites on iPhone in Arabic"></td>
    <td><img src="docs/screenshots/ios/ar-album.png" width="240" alt="An album on iPhone in Arabic"></td>
  </tr>
</table>

<table>
  <tr>
    <td><img src="docs/screenshots/android/ar-today.png" width="200" alt="Today screen on Android in Arabic"></td>
    <td><img src="docs/screenshots/android/ar-calendar.png" width="200" alt="Date picker on Android in Arabic"></td>
    <td><img src="docs/screenshots/android/ar-viewer.png" width="200" alt="Photo viewer on Android in Arabic"></td>
    <td><img src="docs/screenshots/android/ar-1-welcome.png" width="200" alt="Welcome screen on Android in Arabic"></td>
  </tr>
</table>

The photos in these screenshots are samples from [Lorem Picsum](https://picsum.photos),
stamped with past dates. The [Screenshots workflow](.github/workflows/screenshots.yml)
takes them from the real apps on an iPhone simulator and an Android emulator. (A
simulator can't be given photo access without a tap, so on iPhone a debug build
loads the samples from a folder in the app instead.) When Lorem Picsum is down, the
build checks draw plain stand-in pictures and carry on, the Play Store workflow keeps
the current store screenshots, and the App Store and Screenshots workflows stop
rather than take shots without real photos.

## Support

The support page lives in [`docs/index.html`](docs/index.html) and GitHub Pages serves it
at https://njarrar.github.io/Flashback/ (Settings > Pages: deploy from branch `main`,
folder `/docs`). It has the contact, common questions, widget steps and a link to the
privacy policy. The App Store page links to it as the Support URL.

## What it does

- **Today.** Every past year that has photos on this date, newest first. Each year
  gets a large year number, how long ago it was, a share button, and a mosaic of
  that day's photos. While you scroll, the year you are in stays pinned at the top.
  Or switch to one year at a time, or to year cards, from the ••• menu. Swipe
  sideways to move to the next or previous day with photos. Pull down to check the
  library for new photos. Hide a date you'd rather not see again.
- **Pick a day.** A month-and-day calendar (no year, since every year shows at once).
  Tap the date title to open it. Each day with photos shows a tiny copy of one of
  them: a favorite from that day, or the newest year's first photo. One tap opens a
  day. Days still to come this year can't be picked. Swipe to change month. A day
  with no photos offers the closest days that have some.
- **Photo viewer.** Swipe through a day's photos or jump with the filmstrip. Pinch
  or double tap to zoom, swipe down to close, tap to hide the buttons. Heart a photo,
  share it, add it to an album, or delete it from the phone (after the phone asks).
- **Favorites.** Every photo you've hearted, from any day, with its date on each tile.
- **Albums.** On Today, tap Select (or long press a photo), pick photos (tap each one, or drag a
  finger across them), then tap Album. Share an album
  through any app, or save it as a real album in Photos (iPhone) or under
  Pictures/Flashback (Android). Rename or delete it from the album's menu.
- **Reels.** Pick photos on Today and tap Reel (or pick Make a reel in the ••• menu) to
  get a short video for Instagram, TikTok or anywhere. Each photo shows its date and
  year, with a fade, slide, zoom or flash between photos. It ends on the Flashback
  icon. The video is made on the phone.
- **Home screen widget.** A photo from this day in a past year, with its year and
  how long ago, in small and medium sizes. It picks another photo every hour and
  opens Today when tapped.
- **Daily reminder.** One notification a day at a time you choose, and only on days
  that have photos from past years. Tapping it opens that day.
- **Language.** The phone's language by default, or any of the app's 19 languages,
  picked in Settings. Each one is listed in its own name.
- **Looks native on each phone.** The system tab bar and sheets on iPhone, with text
  that grows with the system text size; a large top app bar and navigation bar on
  Android. Light and dark mode.

## What's new in 1.34

Delete photos from the phone, right in the app.

- **Delete in the viewer.** A fifth button, Delete, sits after Info. The phone asks
  first in its own dialog. Once allowed, the next photo slides in ("12 of 19"); after
  the last photo of a day the viewer closes. Opened from an album, the same spot
  reads Remove from album, which only takes the photo out of that album.
- **Delete in the select bar.** On Today, pick photos and tap the bin next to Reel.
  One confirm covers all of them, then select mode ends.
- **Where they go.** iPhone moves them to Recently Deleted, Android 11 and later to
  the trash, both for 30 days. Android 8 to 10 can only delete for good, so they get
  no Delete button. No new permission on either phone.
- **Clean up.** Deleted photos leave Favorites, albums, the calendar and the widget at
  once. Android now also drops photos deleted in other apps from Favorites and albums,
  as iPhone already did.
- **Tests.** Unit tests on both apps for the next photo after a delete and for
  favorites and albums. On Android, an on-phone test taps the real trash dialog
  (Allow and Deny) and checks the library.

## What's new in 1.33

Pick the app's language in Settings, on both apps.

- **Language in Settings.** A new Language row lists Phone language (the default)
  and each of the 19 languages in its own name, such as Deutsch or العربية. A pick
  redraws the app at once in that language, right to left for Arabic, Persian and
  Urdu, with the right font. The widget and the daily reminder follow it too.
- **Dates and digits.** The app keeps the phone's own way of writing dates for the
  picked language when the phone lists it (such as Arabic as in Morocco), and uses
  the phone's region otherwise.
- **Tests** on both apps check that a picked language wins over the phone's, that an
  unknown one falls back to the phone's, and that every language names itself.

## What's new in 1.32

Nine more languages, so the apps now speak 19.

- **German, Italian, Russian, Turkish, Indonesian, Vietnamese, Japanese, Korean and
  Traditional Chinese.** New files in `lang/` (`de`, `it`, `ru`, `tr`, `id`, `vi`, `ja`,
  `ko`, `zh-Hant`), read by both apps. Russian has its own plural forms (1 год, 3 года,
  5 лет). Nunito already has the German, Turkish, Vietnamese and Russian letters;
  Japanese, Korean and Chinese use the phone's own fonts.
- **Traditional Chinese for Taiwan and Hong Kong.** Phones set to `zh-TW`, `zh-HK` or
  `zh-MO` (or any `zh-Hant`) now open in Traditional Chinese instead of simplified.
- **Store pages.** Google Play gets text, release notes, screenshots and a feature graphic
  in all nine. The App Store gets Turkish, Italian, Indonesian and Vietnamese pages, and
  the German, Japanese, Korean, Russian and Traditional Chinese pages from 1.31 now show
  the app in their own language, with matching header and search results images.
- **Widget picker text** in each new language on Android, and the Android build now keeps
  the Urdu, Bengali, Persian and Hindi widget text it used to drop.
- **Release checks** cover all 19 languages: plural forms, store folders, the on-phone
  tests and the screen sweeps.

## What's new in 1.31

The App Store page now speaks the languages of the countries Apple Ads runs in. The apps
themselves are the same as 1.30.

- **Ten more App Store languages.** Store text and framed screenshots in German, Japanese,
  Korean, Russian and Traditional Chinese, plus English for the UK, Australia and Canada,
  Spanish for Mexico and French for Canada (`app-store/listing/`). The app has no German,
  Japanese, Korean or Russian yet, so those pages show the English app with headlines in
  their own language, and say so in the description. A Traditional Chinese phone gets the
  simplified Chinese app.
- **Header and search results images.** `app-store/creative/<lang>/` holds a 21:9 product
  page header and a 3:2 search results image for each store language, made by
  `.github/screenshots/creative.py` from the App Store screenshots. iOS 27 shows them on
  the store page and in search, and Apple Ads uses them for Today tab and search results
  ads. Upload them in App Store Connect (see `app-store/README.md`).
- **App Store countries workflow.** Lists the countries the iPhone app is on sale in, and
  turns on the ones asked for (or all EU countries).

## What's new in 1.30

Four new languages, for Pakistan, Bangladesh, Iran and India.

- **Urdu, Bengali, Persian and Hindi.** Both apps now speak `lang/ur.xml` (Urdu, as in
  Pakistan), `lang/bn.xml` (Bengali, as in Bangladesh), `lang/fa.xml` (Persian, as in
  Iran) and `lang/hi.xml` (Hindi), ten languages in all. Urdu and Persian read right to
  left, like Arabic. Dates stay on the Gregorian calendar, and digits follow the phone,
  so Persian and Bengali get their own digits.
- **A font for Persian and Urdu.** Tajawal lacks letters these languages use (such as
  پ گ ک ی ے ں ہ), so they use Vazirmatn (SIL Open Font License) in the app, the widget
  and reels. Hindi and Bengali use the phone's own fonts.
- **Google Play in four more languages.** Store text, release notes, screenshots and a
  feature graphic in Urdu, Bengali, Persian and Hindi, plus Latin American Spanish
  (`es-419`, for Cuba and the rest of Latin America) with the Spanish text. The App
  Store listing files are ready too; the App Store review workflow skips a language
  App Store Connect does not take.
- **Release checks** cover the four new languages: plural forms, the on-phone tests, and
  every screen on the emulator and simulator sweeps.

## What's new in 1.29

Android fixes for a crash and a freeze that Google Play reported. iPhone is unchanged.

- **Reminder crash.** Since 1.24, tapping the daily reminder while the app was closed
  crashed it on launch. The reminder sends the day as two numbers, and the app also kept
  the shown day under the name "day", as text, in the same place. It now keeps it under its
  own name, reads it only as text, and reads the reminder's day as a number or as text.
- **Widget freeze.** The widget's time limit could not stop a slow photo search or decode,
  so on a slow phone Android could report the app as frozen. The limit now always holds.
- **Release checks.** A new on-phone test opens the app from the reminder, the widget and
  odd intents, also after a restart, and the store build check does the same cold starts.

## What's new in 1.28

A new look and bug fixes from a full audit of both apps.

### New look

- **Warmer colors.** Colors shift a little warmer, and the main button on Welcome and
  Album turns blue. Coral stays only on hearts, the picked day and the active tab.
- **Year row on Today.** A row of year buttons under the date jumps straight to that year.
  On Android the date moves up next to Select, so photos start higher.
- **Calendar dots.** A small dot under each day that has photos.
- **Welcome art.** New picture cards, and Android now shows them too.
- **Photo viewer.** The buttons sit in a dark rounded bar, the heart pops when you tap it,
  a soft glow takes its color from the photo, and year buttons sit above the photo strip.
- **Album bar.** Share, Make a reel and Save sit on one row.
- **Favorites by year.** Favorites are grouped under year headings.
- **Places row** on Albums, and hearts on photos sit on a small dark circle.
- **Icons.** Dark and tinted iPhone home screen icons, and an Android themed icon.
- **Video ad.** Louder, clearer music and sound effects, checked against store loudness.

### Bug fixes


- **Picking photos.** On iPhone, long press and drag picks a row of photos again, and it
  now works in Favorites on both apps. The drag no longer stops the list from scrolling.
- **Limited photo access.** Photos you add in Apple's "Selected Photos" picker, or in
  Android's photo picker, show up as soon as you close it. Revoked access in Settings is
  noticed when you come back to the app, on both phones.
- **Reminder.** On Android the reminder no longer cancels itself after it runs, and it
  sets itself again when the phone changes time zone or clock time. A reminder tap no
  longer gets undone when the app catches up to today.
- **Reels.** A photo that can't load shows a Retry button instead of spinning forever.
  The phone stays awake while a reel is being made. Android picks another video encoder
  when the first one fails, and no longer crashes on a recycled photo. Long titles shrink
  to fit, and Arabic dates no longer jump across the dot.
- **Widget.** The iPhone widget uses less memory and doesn't wait long for iCloud.
- **Places.** Turning location off in Settings, or an "Allow once" that ran out, now
  turns Places off cleanly. Home city picks match by city, not by name.
- **Store rules.** The iPhone app now lists why it reads saved dates and file times
  (Apple asks for this), and the widget says why it reads photos.
- **Text.** Better Arabic for "two years", Chinese without stray spaces, and three unused
  words removed. Store pages mention Places and the photo calendar. The privacy policy
  now says Android backup is off and reels save to Movies/Flashback.
- **Video ad.** Screen recordings in the ad now play to the end, instead of a frozen frame.
- **Release checks.** Every language file is checked for matching words, `{slots}` and
  plural forms, and unused words fail the check. Android store shots now catch the first
  welcome screen and hide the Wi-Fi "!" mark. Workflows get only the access they need.

## What's new in 1.27

- **Release QA in six gates.** Every update now passes the checks in [docs/QA.md](docs/QA.md)
  before it reaches a store. No one needs a test phone: emulators, simulators and Google's
  lab phones do the checking.
  - **Quick checks** on every push ([release_check.py](.github/qa/release_check.py)): both
    apps carry the same version, the README has its "What's new", store text exists in
    every language and fits each store's limits, Android asks for no new permission, and every word the code asks for is in `lang/en.xml`.
  - **Screen sweep** ([Release QA](.github/workflows/release-qa.yml)): a new Android "qa"
    build (the release build, shrunk by R8 the same way, plus the launch options that open
    each screen) opens every screen in all six languages, and in dark mode in English and
    Arabic, on Android 8 and Android 16. A screen fails when it shows a raw text key or draws
    nothing, and the run fails on any crash or freeze.
  - **iPhone screen sweep**: the optimized Release build, with the same screen launch options,
    opens every screen in all six languages and in dark mode on iOS 18 (iPhone SE) and iOS 26
    (iPhone 17 Pro Max). The simulator has no text tree, so Apple's Vision text reader
    ([ocr.swift](.github/qa/ocr.swift)) reads each screenshot and the run fails on a raw key,
    a blank screen or a crash report. iOS 17 stays supported but GitHub's Macs can't run it.
  - The Play Store workflow runs the Android half of Release QA and the App Store workflow the
    iPhone half. Neither uploads unless its half passes.
  - Android store builds ignore the screen launch options; only debug and QA builds take them.

## What's new in 1.26

- **Android shows its words again.** Since 1.24 the Android app showed text keys such as
  `reminder_title_years` in place of words, on every screen and in the daily reminder.
  1.24 had added a setting to the XML reader that Android's own reader refuses, so no
  file in `lang/` loaded. Each setting is now tried on its own, a failed load is logged
  and tried again, and the reminder skips a day before it would ever post a key. The
  iPhone app was not hit; its reminder now makes the same check before it is set.
- **Release QA.** The desktop tests read `lang/` with a different XML reader, so they
  passed. Now the checks run where the apps run:
  - [On-phone tests](android/app/src/androidTest/java/com/njarrar/backthen/OnPhoneTextTest.kt)
    on an Android emulator: every language file loads with Android's reader, every word
    and plural comes out as text, the reminder text is right in all six languages, and
    the real reminder job posts real words.
  - A raw key check ([.github/qa/](.github/qa/)) reads the text of every screen the
    emulator scripts open (release smoke test, store screenshots, text check) and fails
    the run if any screen shows a key.
  - iPhone unit tests read every word and the reminder text in all six languages on a
    simulator.
  - The Play Store workflow runs the Android checks before anything goes to Play, and
    the App Store workflow runs the iPhone tests before anything goes to Apple. A failed
    check stops the upload.

## What's new in 1.25

- **Video ad.** A new [Video ad](.github/workflows/video-ad.yml) workflow makes an ad for
  the app from the real iPhone app, in all six languages. It records each screen on the
  simulator with the sample photos, then [ad/](ad/README.md) (a small
  [Remotion](https://www.remotion.dev/) project) lays out captions and motion and renders
  a 30 second and a 15 second cut for Reels, TikTok and Shorts, and a 25 second App Store
  preview. Run it from the Actions tab; the videos land on the `video-ad` release. Soft
  music made from scratch plays under every cut, with quieter sound effects on top.
- **Videos on the stores.** The App Store review workflow now puts the App Store preview
  on each store language. Google Play takes a YouTube link: put it in
  `play-store/listing/<locale>/video.txt` and the Play Store workflow adds it.
- The apps themselves don't change in this version.

## What's new in 1.24

A large round of fixes across both apps. Nothing here sends anything off the phone.

- **Crashes and hangs.** The widget no longer goes blank when one photo has no date,
  or crashes on a photo with a very old date. Making a reel no longer hangs when the
  video writer fails, uses less memory, and on Android picks a video size the phone's
  encoder supports.
- **Saved data.** Edits made while the city list loads are no longer lost. A broken
  state file is kept as a backup instead of wiped. On Android, albums saved to the
  gallery no longer show up twice on Today. Reminders keep coming after 30 days with
  no new photos, a reminder tap on a closed app opens the right day, and dates stay
  right after a change of time zone.
- **Photo access.** If you say no to photo access, the welcome screen offers Open
  Settings. With limited access, Today and Settings show a banner with a Manage button.
- **Today.** The date title no longer shows twice while scrolling. Hide date moved to
  the bottom of the ••• menu, and its message has an Undo button. Select mode has
  Select all and Select year. Messages wrap to more lines, show a mark for success,
  info or error, and screen readers read them out.
- **Viewer.** While a photo loads from iCloud you see its thumbnail, and a Retry
  button if it fails. Darker shades at the top and bottom keep the buttons readable on
  bright photos. A new Info button shows the photo's date and place.
- **Albums and reels.** Remove a photo from an album, make a reel from an album, and
  make a new album right from the Albums tab. The reel editor has a bigger scrubber
  and a Photos tab.
- **Calendar and Settings.** Tap the month to jump to any month. Settings has a Close
  button, a home city you can change, a time picker for the reminder and an open
  source licenses row. Days after today stay locked, as before.
- **Easier to read.** Darker shades behind white text on photos, darker grey text,
  bigger tap targets, and on iPhone stronger colors when Increase Contrast is on. The
  coral stays the same.
- **Android.** The share button uses the Android share icon. App backup is off, since
  photo IDs change on a new phone anyway, and this keeps the photo city list off
  backup servers. Android 13 and later can pick the app's language in Settings.
- **Languages.** Grammar fixes in Arabic, Spanish, French, Portuguese and Chinese, and
  new words for all the above in all six languages.

## What's new in 1.23

- **Portuguese and Chinese.** Both apps now speak Portuguese (as in Brazil) and
  simplified Chinese, on top of English, French, Spanish and Arabic. They follow the
  phone's language: a phone set to any Portuguese gets `lang/pt.xml`, and one set to
  any Chinese gets `lang/zh.xml`. Spanish was checked and already had every word.
- **Store pages in six languages.** The App Store and Google Play get the name,
  description, keywords, release notes, screenshots and feature graphic in Portuguese
  and Chinese too. The App Store review workflow now adds a store language that App
  Store Connect doesn't have yet, and keeps each language's description and keywords
  the same as the files in `app-store/listing`. Chinese headlines on the screenshots
  use Noto Sans CJK.

## What's new in 1.22

Steadier and smoother, mostly on iPhone. It started from a crash log: the app froze on
an iPhone 17 Pro and iOS closed it.

- **No more freeze on Today (iPhone).** The Select and ••• buttons at the top shrank
  a little once the date title slid under the bar. The bar's height also places the
  title, so shrinking moved the title back out and the bar grew again. If scrolling
  stopped at that point, the two kept flipping until the app froze. The bar now keeps
  one size.
- **Smoother scrolling (iPhone).** Today rebuilt every photo on screen on each scroll
  frame. Now it only redraws when the top bar's look changes.
- **Photos load as they come near the screen (iPhone).** A day with hundreds of
  photos used to start loading all of them at once. Now each photo loads within a
  screen of view and lets its picture go when it is far away. Tiles show a quick
  copy at once, then the sharp one.
- **Less memory in the viewer and reels (iPhone).** The viewer asked for each photo
  big enough to fill 2048 px, so a panorama came back about 8,000 px wide. It now
  loads the whole photo inside 2048 px, and reels do the same.
- **Faster sharing (iPhone).** JPEG, HEIC and PNG photos go out as they are, keeping
  their date and place. Other types, such as ProRAW, become a JPEG up to 4096 px. The
  Share buttons show a spinner while photos get ready and ignore a second tap.
- **New photos counted on their own (iPhone).** After you take a few photos, the next
  launch counts just those, using Photos' record of changes, instead of scanning the
  whole library and every photo's location again. Deleted or edited photos still
  start a full scan.
- **City list read in the background (both apps).** The list of about 12,000 cities
  behind Places you go back to was read while a screen was drawing, which stopped the
  app for a moment.
- **Widget doesn't go blank (iPhone).** It shows a photo that's already on the phone
  before waiting on one from iCloud.

## What's new in 1.21

- **Tapping a photo opens that photo.** On iPhone, a tap on Today could open a
  different photo, often the one below or the last photo of the year, and sometimes
  did nothing at all. Tiles fill their box with the photo, and the parts that spill
  past the box were hidden but still took taps. A tall screenshot in the wide last
  tile reached about 300 pt up and took the taps for the rows above it. Each tile now
  takes taps only inside its own box. The same fix covers Favorites, albums and
  Places. Android never had this problem; its version number moves up so both apps
  stay at 1.21.

## What's new in 1.20

- **Make a reel.** On Today, tap Select, pick two or more photos and tap Reel. Or pick
  Make a reel in the ••• menu to use every photo from that day. The reel editor plays
  a preview and has three tabs:
  - **Date stamp:** Big year (the year in large type with the date and "years ago"
    under it), Film date (an orange date in the corner like old film cameras, with a
    warm tint and grain) or Clean (a small dark tag with the date).
  - **Transition:** Fade, Slide, Zoom or Flash. With Reduce Motion on, Flash turns into
    Fade.
  - **More:** order (newest first by default, or oldest first), speed (2, 2.8 or 3.8
    seconds a photo), size (9:16, 4:5 or 1:1), whole photo or fill the frame, and the
    end card on or off.

  The reel opens with a title card ("3 years · 2015 to 2025") and ends on the Flashback
  icon. There is no music. Dates stay in the top part of the frame so the buttons
  social apps put at the bottom don't cover them. Share sends the video to any app;
  on iPhone, Save Video in the share sheet puts it in Photos, and on Android, Save puts
  it in Movies/Flashback. A reel holds up to 30 photos.
- **Made on the phone.** The app draws each frame itself and writes an H.264 MP4
  (AVAssetWriter on iPhone, MediaCodec on Android). Nothing goes to a server, and the
  app still needs no internet access.
- **Tested for real.** New unit tests on both apps check the timing, order, stamps
  and saved options, and the iPhone tests write real videos and read frames back. The
  Text check workflow now opens the reel editor in English and Arabic with big text,
  and makes a real reel on the iPhone simulator and Android emulator, keeping four
  frames to look at.

## What's new in 1.19

New App Store pictures. Nothing changes inside the app.

- **Framed screenshots with headlines.** Each App Store screenshot now sits in a phone
  frame on the app icon's blue, under a short headline that names one feature: this day
  in past years, the calendar, the photo viewer, favorites, albums, and privacy. The
  shots with real photos come first and the welcome screen comes last. Headlines are in
  English, French, Spanish and Arabic, in `app-store/listing/<language>/captions.txt`.
- **No more blank first shot.** The welcome screen had not drawn yet when the old first
  shot was taken. The workflow now waits longer.
- **A fuller calendar shot.** Early in a month most days are still to come, so the
  calendar looked grey. The sample photos now fill a whole month, and the screenshot
  opens the calendar on it.
- **Screenshots go up from GitHub.** The App Store review workflow now puts the
  screenshots from `app-store/screenshots` on the new version before sending it.

## What's new in 1.18

A design pass on both apps.

- **More photos at the top of Today.** Select and ••• no longer have a row of their
  own. The date sits beside them and shrinks into the bar as you scroll, so the first
  year's photos start higher. On Android the wide gap under the date is gone too.
- **Readable calendar days.** Each day's photo now has a light dark wash under its
  white number, so the number reads on bright photos. The Today button in the
  calendar is now a gray pill.
- **One grid style.** Favorites and album pages use the same side margin, gaps and
  rounded corners as Today. Each favorite shows its full date ("Oct 18, 2025"), since
  favorites come from many days.
- **Calmer photo viewer header.** "3 of 23" moved to a small pill across from the
  close button. The line under the date now holds only when the photo was taken.
- **Smaller year headings.** Years drop from 56 pt to 40 pt, so they no longer
  outshout the date title.

## What's new in 1.17

- **Drag to pick many photos.** In select mode, drag a finger sideways across the
  photos on Today to pick every one it passes, as in the Photos app. Up and down still
  scrolls. After a long press starts selecting, keep the same finger moving to pick
  more. Start on a photo that is already picked to unpick instead. Near the top or
  bottom edge the list scrolls on its own.
- **No more overlapping text with large text sizes.** On a Samsung S23 Ultra with a
  bigger font and display size, the welcome screen drew the front print's caption over
  the headline, cut off the year on the left print, and put the privacy line under the
  navigation buttons. The prints now scale to the room the words leave (and step aside
  when there is too little), the words scroll when they must, and the buttons stay above
  the system bars. Buttons grow and wrap their words instead of cutting them off, sheets
  on Android open all the way, Android tab labels stop growing past 130%, and on iPhone
  the select bar, album buttons and share sheet make room for large text.
- **Text check.** A new [Text check workflow](.github/workflows/text-check.yml) takes
  every screen in English and Arabic with big text: on an iPhone SE at the largest
  standard size and an iPhone 16 Pro Max at an accessibility size, and on an Android
  phone at 130% font with a bigger display size and at 200% font, with the three-button
  navigation bar. It runs on every branch push and puts the pictures on a
  `text-check-shots/<branch>` branch.
- **App Store updates from GitHub.** The App Store review workflow now makes the new
  version in App Store Connect (or renames one that was never released, so Apple's
  messages about it stay with it), waits for the uploaded build and picks it, fills in
  What's New, and sends it for review.

## What's new in 1.16

- **Ready for the App Store.** A new [App Store workflow](.github/workflows/app-store.yml),
  run by hand from the Actions tab, builds the iPhone app with Xcode 26, signs it and
  sends it to App Store Connect, where it shows up in TestFlight. It also takes 6.9 inch
  iPhone screenshots in all four languages. [app-store/](app-store) holds the store
  text in English, French, Spanish and Arabic and a step by step guide.
- The iPhone app now has a privacy manifest that says it collects nothing and tracks
  nothing, and it tells App Store Connect it uses no encryption of its own, so that
  question no longer comes up on each upload.
- No changes to how either app works.

## What's new in 1.15

- **New name: Flashback.** The app used to be called Back Then. The icon, colors and
  everything else stay the same. The new name shows under the icon, on the welcome
  screen, in the widget, in the photo and location prompts, and on Google Play, in all
  four languages.
- On Android, albums you save now go to Pictures/Flashback. Albums saved before stay in
  Pictures/Back Then; saving one again puts the new copy in Pictures/Flashback.

## What's new in 1.14

- **Year cards.** A third way to see Today, next to All years and One year at a time:
  pick Year cards from the ••• menu or Settings. Each year becomes a big card with a
  favorite from that year (or its first photo), the year, and a line like "6 years
  ago · Friday, 4 photos". Swipe up and down to move from year to year, with dots
  below showing where you are; sideways still moves between days. Tap a card to see
  all of that year's photos, or use its share button. While selecting, a tap picks
  or unpicks the whole year.
- **Dates on the places card.** The "You've been to Paris before" card now says when:
  "3 trips, from May 2019 to June 2023. 214 photos."
- The layout choice in Settings now lists its three options one above the other, so
  the longer names fit in every language.

## What's new in 1.13

- **Swipe between days.** On Today, swipe sideways to go to the next or previous day
  with photos. Empty days get skipped, and a short note says how many. It stops at
  today and at January 1, like the calendar. Up and down still scrolls, and the year
  buttons keep their own sideways scroll. Screen readers get next and previous day
  actions on the date title.
- **Places you go back to.** When you're in a city you've been to before, away from
  home, Today shows a card: "You've been to Paris before", with your trip and photo
  counts and a few photos from the last visit. "See Paris" opens a page with every
  trip there, newest first. Places is off until you turn it on (the app asks once,
  and Settings has a switch). It uses rough location only while the app is open, and
  only the city ever counts, matched against a list of cities with 50,000 people or
  more built into the app ([places/](places/)). Nothing leaves the phone. Home is the
  city with the most photo days in the last two years, so it never shows a card
  there. Closing the card hides it until you're somewhere else. City names show in
  English or the local Latin spelling in every language. On Android the first pass
  reads the place from each photo file, which takes a while on big libraries; it
  runs in the background and keeps its progress.
- **Long press to select.** On Today, long press any photo to start selecting, with
  that photo already picked. The Select button still works too.
- **Time in the viewer.** The viewer header now shows when the photo was taken, like
  "1 year ago · Friday 4:12 PM", in your phone's 12 or 24 hour setting.
- **Less work at launch.** The app used to read every photo's date in the background
  each time it started cold, just to check that nothing had changed. It now saves
  that check with the day index, so a launch skips the scan when the library is the
  same. This saves battery on big libraries.

## What's new in 1.12

A design pass from two reviews of the apps.

- **A calmer top bar on Today.** The bar now holds only Select and a ••• menu. The
  menu has Hide date, All years, One year at a time, and Settings. Tap the date title
  to open the calendar. Each year shows its number with a plain share button, and one
  line under it: how long ago, the weekday, and the photo count.
- **Photos in the calendar.** With normal photo counts most days ended up the same
  pale shade. Now each day with photos shows a tiny copy of a favorite from that day,
  or else the newest year's first photo, with the day number in white. The picked
  day gets a coral ring. Past days with no photos are gray, so they read apart from
  days still to come. The legend and hint line are gone.
- **One tap on Android.** The Android calendar is now a bottom sheet like the iPhone
  one. One tap on a day opens it, with no OK button.
- **"Show my photos".** The welcome button no longer shows the Apple logo, and the
  privacy line under it is easier to read.
- **Hearts stay readable.** A soft dark wash in the tile corner keeps the heart clear
  on bright photos, and screen readers now say "Favorite photo" for hearted photos.
- **Photo viewer.** The header says where you are, like "3 of 5". The buttons have
  short labels under them, and filmstrip thumbnails are easier to hit. On Android the
  status bar icons stay light on the dark viewer.
- **Small fixes.** Year buttons, the Back to today button and the reminder time are
  easier to tap. On iPhone, Reduce Motion turns off the press and toast motion. The
  toast check mark shows in dark mode. Android stays in portrait, like the iPhone app.

## What's new in 1.11

- **GitHub can send updates to Google Play.** Running the Play Store workflow now
  uploads the new bundle to the closed test with its release notes, and updates the
  store text, icon, feature graphics and screenshots in all four languages. It needs
  a Google service account key in the `PLAY_SERVICE_ACCOUNT_JSON` secret; step 9 of
  [play-store/README.md](play-store/README.md#9-let-github-send-updates-to-play) shows
  how. Without the key the workflow works as before. No app changes.

## What's new in 1.10

Fixes from a full code check.

- **Today keeps up with the date.** Phones keep the app open in the background, so
  coming back the next morning used to show yesterday. Now Today moves to the new
  day, unless you had picked another day yourself.
- **Reminder time changes take hold on Android.** Before, a new time was ignored once
  the first reminder had gone off. On iPhone, tapping the time button quickly no
  longer leaves some days at an older time.
- **Safer saves on Android.** If the save file ever fails to load, the app keeps it as
  `state.bad.json` instead of writing over it, so albums and favorites can be brought
  back. A full disk no longer crashes the app.
- **Hidden days stay hidden in the iPhone widget.** If the widget can't read the app's
  settings, it asks you to open the app instead of showing photos.
- **Better Save to gallery on Android.** HEIC and PNG photos keep their own type
  instead of being labeled JPEG, saving an album again skips photos already there,
  and the button no longer shows on Android 8 and 9, where it could never work. The
  unused storage permission is gone.
- **Sturdier reminder taps.** The Android app checks the day it is asked to open, so
  another app can't crash it with a bad date.
- **Built apps moved to a GitHub release.** The APK, Play bundle and iPhone Simulator
  app now go on the [Latest build](../../releases/tag/latest-build) release instead of
  the `build/` folder, so the repo no longer grows by about 25 MB with every build.
- Unused code left from Google Photos is gone.

## What's new in 1.9

Photos on the phone only. Google Photos sign-in is gone from both apps.

- **One source.** The apps read the phone's library (Apple Photos on iPhone, the
  gallery on Android) and nothing else. The welcome screen has one button, and the
  "..." menu no longer lists Google Photos.
- **No internet.** The Android app no longer asks for internet access, and neither
  app talks to any server. The Google sign-in library is out of the Android build.
- **Clean update.** Photos picked from Google Photos in 1.8 drop out of Favorites and
  albums, and the app deletes its copies of them and the saved Google sign-in. Phone
  photos, albums, hidden days and settings stay as they were.
- **Privacy policy and Play listing** now say the app uses only photos on the phone.
  The Data safety answers stay "no data collected or shared".

## What's new in 1.8

Google Photos sign-in.

- **Google Photos turned on.** The iPhone app now carries its Google client ID, so
  Add Google Photos opens the Google sign-in instead of saying the build has no
  client ID. Android finds its Google client by package name and signing key.
- **Steady signing key for the test APK.** The Build apps workflow now signs the
  Android APK in build/ with the Play upload key when it is in GitHub secrets.
  Before, each run made a new throwaway key, so Google could never match it.
- **Smaller, harder to read release build.** The Android release build now runs R8,
  which strips unused code and renames the rest. Google Play warned about the 1.6
  bundle for skipping this. A new CI job installs the shrunk build on an emulator and
  fails if it crashes.
- **Setup guide** for the Google Cloud steps (removed in 1.9 with Google Photos).

## What's new in 1.7

- **Home screen widget, on both phones.** Add "Flashback" from the widget picker. It
  shows a photo from this day in a past year, with the year and how long ago, and
  picks another photo from the day every hour. Tap it to open Today. With no photos
  that day, or before you allow photo access, it shows the date and a short note.
  Hidden days never show up in it. On iPhone it shows photos from the phone's
  library; on Android it also shows your Google Photos picks.
- **Only today and past days in the calendar.** Days still to come this year are
  greyed out and can't be tapped.
- **Calendar colors follow the photo count.** Before, each day's shade came from its
  rank among your other days, so a day with 3 photos could look as dark as one with
  300, and the lightest shade was hard to see. Now the shade follows how many photos
  a day has, on a log scale (1, a few, around 10, dozens, a lot), in five shades from
  a clear tint to a deep brick red. The top shade starts where your busiest tenth of
  days are, so one huge day (a wedding, a trip) doesn't make every other day look
  empty. The deep red is darker than the coral used for the chosen day, so the two
  don't mix up.

To try the iPhone widget from Xcode: run the app once, then add the widget from the
home screen. The app and widget share a small settings file through an App Group
(`group.com.njarrar.backthen`), so the widget knows your hidden days. Xcode sets it
up when you pick your team for both the **BackThen** and **BackThenWidget** targets.

## What's new in 1.6

Ready for Google Play.

- **Play Store kit.** A new [Play Store workflow](.github/workflows/play.yml) builds
  a release bundle (`build/BackThen-Android.aab`), takes phone screenshots in all
  four languages, and makes the app icon and feature graphics. The store text,
  privacy policy and a step by step guide live in [play-store/](play-store).
- **Signed release builds.** The release build signs with your Play upload key when
  the key is in GitHub secrets. The key never goes in the repo.
- **Android 16.** The Android app now targets Android 16 (API 36), which Google Play
  needs for new apps since August 31, 2026.
- **No advertising ID.** The Android app blocks the advertising ID permission, since
  it has no ads or tracking.
- The Screenshots workflow can shoot any set of languages (`LANGS`).
- **Privacy policy.** [play-store/privacy-policy.md](play-store/privacy-policy.md) covers
  what each app reads and keeps, Google Photos and Google's Limited Use rules,
  backups, sharing, and your rights. Play links to it.

## What's new in 1.5

Faster loading and scrolling, a calendar that shows how full each day is, and a
round of small fixes, on both apps.

- **Calendar shows how full each day is.** Before, a day's shade came from how many
  years had photos, so with a few years of photos almost every day looked the same.
  Now the shade comes from how many photos the day has. Days with photos are ranked
  and split into four even groups, from light to dark, so the shades spread out
  whether you have a hundred photos or a hundred thousand. A Fewer to More key sits
  under the month, and screen readers hear "October 16, 12 photos from 3 years".
- **Faster opening.** Coming back to the app no longer reads the whole library when
  nothing changed. A day's photos come from one library query instead of one per
  year. The day counts, favorites and date formats are worked out once and kept,
  instead of on every redraw.
- **Smoother scrolling.** Photos that scroll away stop loading. Thumbnails already
  in memory show at once with no gray flash. Google Photos files are shrunk while
  they load instead of after. On Android, Favorites and album pages build only the
  rows on screen, and Today's photo mosaic lays out in one pass.
- **Pull to refresh on Android,** as on iPhone. On both apps it always reads the
  whole library again, even when the quick check says nothing changed.
- **Fixes.**
  - Photo viewer: dragging up no longer moves the photo off the top, and a drag that
    went up first no longer closes the viewer.
  - Today reloads when new photos land on a day that already had some.
  - Turning off Google Photos updates the daily reminder.
  - The calendar's arrows keep up with quick taps (iPhone).
  - Tapping the reminder closes an open photo and shows Today; turning the phone no
    longer jumps back to the reminder's day (Android).
  - An album named with braces, such as "{n}", shows its name as typed.
  - Sharing skips a Google photo whose file is gone instead of failing, cleans up
    its temporary files, and sends JPEGs as they are, with their date and place.
  - Share album and Save are off for an empty album.
  - Arabic: the photo stack in the share sheet stays inside its box.
  - Adding Google photos while offline says it failed instead of opening the Google
    sign-in page (iPhone), and a failed Google download leaves no half file behind.

## What's new in 1.4

- **Four languages.** English, French, Spanish and Arabic. The app follows the
  phone's language (on iPhone, also the app's own language in Settings). Dates,
  times and numbers are written the way that language writes them, so French gets
  "16 octobre" and a 24 hour clock.
- **Arabic, right to left.** Every screen flips: the back arrow, the calendar (the
  first day sits on the right and swipes go the other way), the photo mosaic, the
  viewer and the tab order. Arabic text uses the Tajawal font, since Nunito has no
  Arabic letters, with normal letter spacing (tight spacing breaks joined letters)
  and taller lines. Counts use all six Arabic plural forms, such as صورتان for two
  photos, and digits follow the phone's setting (Western or Arabic).
- **One file per language** in [`lang/`](lang), shared by both apps. See
  [Languages](#languages) for how to add one.
- **iPhone unit tests** run in CI again, with new tests for the language files on
  both apps.
- **Everything from 1.1 in the new design.** Hidden dates, one year at a time and
  the share sheet now sit in the 1.3 design and speak all four languages. The Hide
  date button is in the top bar on iPhone and next to the photo count on Android.
- **Gregorian dates everywhere.** A phone set to the Hijri calendar (the default in
  Saudi Arabia) still sees the right day's photos, and dates read the usual way.
- **Built apps in `build/`.** An Android APK and an iPhone Simulator app,
  rebuilt by the Build apps workflow.

## What's new in 1.3

A design pass to make the app calmer and easier to use. Every change is on both
apps.

- **Tabs keep their place.** Switching tabs keeps each tab's scroll position and
  open album. Tap the active tab again to go back to the top. On iPhone the tab bar
  is now the system one, and an album page has the normal back swipe.
- **Today header.** The buttons read Select, calendar, then the menu. Share moved
  into each year's header as a round button, and there is less empty space above the
  first year. On Android the date is the title of the top bar.
- **The year stays in view.** While you scroll, the top bar blurs and shows a small
  date title, and the current year pins under it until the next year pushes it out.
- **Photo grids.** Favorites and album pages run edge to edge with thin gaps. The
  year on Favorites tiles is a small chip instead of a dark gradient.
- **Photo viewer.** Zoom, swipe down to close, tap to hide the buttons, and a
  filmstrip in place of the page dots and "3 of 23".
- **Calendar.** Days are shaded by how many years have photos instead of dotted.
  Swipe to change month; a Today button shows when you are away from today.
- **Album page.** Two clear buttons, Share album and Save, with Rename and Delete in
  the menu. Rename is new.
- **Welcome.** The three prints show small drawings, and a line says your photos
  stay on the phone.
- **Under the hood.** Text grows with the iPhone text size, every iPhone corner is
  smooth and on one scale, album rows answer a press at once, and light haptics mark
  picks, hearts, new albums and month or photo changes.

## What's new in 1.1

- **Hidden dates.** Hide a date with the "Hide date" button on Today (the eye on
  iPhone) or from the "..." menu. It stops coming up on
  its own: no reminder, no calendar shading, and it isn't offered as a nearby day. The
  menu lists hidden dates so you can show any of them again.
- **One year at a time.** A second layout from the design, picked in the "..." menu.
  Year buttons stay at the top, each year gets a huge year number and two columns
  of photos, and arrows step to the next or previous year.
- **Share sheet.** Sharing a year, a selection or an album now opens a sheet with a
  preview first. From there, send the photos through any app or save copies to an
  album in Photos (iPhone) or under Pictures/Flashback (Android).
- **Reminder time** shows in the phone's 12 or 24 hour style.
- **Fixes.** Settings are saved in order, so a fast run of taps can't leave an older
  state on disk. A failed album save on Android no longer leaves empty files in the
  gallery. Google Photos calls time out instead of hanging, and the sign-in token is
  only ever sent to Google. iPhone keeps recent thumbnails in memory, so scrolling
  back up doesn't reload them.
- **iPhone unit tests**, run in CI alongside the Android ones.

## Where the photos come from

**The phone's library**, through PhotoKit on iPhone and MediaStore on Android. On
Android this includes Google Photos pictures that are stored on the phone. The apps
have no account, no sign-in and no server, so nothing leaves the phone unless you
share it.

## Languages

Every word the apps show lives in one XML file per language in [`lang/`](lang):
`en.xml`, `fr.xml`, `es.xml`, `ar.xml`, `pt.xml` (Portuguese, as in Brazil),
`zh.xml` (simplified Chinese), `ur.xml` (Urdu), `bn.xml` (Bengali), `fa.xml` (Persian)
and `hi.xml` (Hindi). Both apps read the same files. Android
packs the folder as app assets; on iPhone a build step copies it into the app.

```xml
<language name="Français" dir="ltr" script="latin">
    <string name="tab_today">Aujourd'hui</string>
    <string name="photos_from_years">{photos} sur {years}</string>
    <plurals name="photos">
        <item quantity="one">{n} photo</item>
        <item quantity="other">{n} photos</item>
    </plurals>
</language>
```

At launch each app picks the first language in the phone's list that has a file,
and falls back to English. A language picked in Settings wins over the phone's list;
"Phone language" goes back to the phone's. A word missing from a file also comes from English.
Words hold `{slots}` that the app fills in, so each language can put them in its
own order. In code, `L.s("tab_today")` gets a word and `L.p("photos", 3)` gets a
plural, the same on both apps.

**To add a language:**

1. Copy `lang/en.xml` to `lang/<code>.xml`, such as `de.xml` or `pt-BR.xml`.
2. Set `name`, `dir="rtl"` for a right to left language, and `script="arabic"` for
   one written in Arabic script. Arabic script uses Tajawal; add `font="vazirmatn"`
   when the language has letters Tajawal lacks (Persian, Urdu).
3. Translate the text between the tags, keeping the `{slots}`. Give each plural the
   forms the language uses (`zero`, `one`, `two`, `few`, `many`, `other`).
4. On Android, add `android/app/src/main/res/values-<code>/strings.xml` with the
   widget description, since the widget picker reads it before the app runs.
5. Run the tests. They check that the file has every word and the same slots.

That's all for both apps. If the language has plural rules the apps don't know yet,
add a line to `pluralForm` in `ios/BackThen/Core/Lang.swift` and
`android/.../core/Lang.kt`; the common ones are already there.

## Running the apps

| | iPhone | Android |
|---|---|---|
| Needs | Xcode 16 (Xcode 26 for the App Store), iOS 17 or later | Android Studio, Android 8 or later |
| Open | `ios/BackThen.xcodeproj` | the `android/` folder |
| Run | pick your team under Signing, then Run | Run, or `cd android && ./gradlew installDebug` |
| Tests | Product > Test (⌘U) | `./gradlew testDebugUnitTest` |

GitHub Actions builds both apps and runs their unit tests on every push. The Android run also uploads a debug
APK you can install on a phone.

### Built apps

The [Latest build](../../releases/tag/latest-build) release holds ready-made copies of
both apps. The [Build apps workflow](.github/workflows/build.yml) makes them; run it
again from the Actions tab after app changes. Each run replaces the files.

| File | What it is | Where it runs |
|---|---|---|
| `BackThen-Android.apk` | Debug build of the Android app | Any Android 8 or later phone. Open the file on the phone and allow installs from that source. |
| `BackThen-Android.aab` | Release bundle for Google Play, made by the [Play Store workflow](.github/workflows/play.yml) | Upload to the Play Console. It can't be installed on a phone directly. See [play-store/README.md](play-store/README.md). |
| `BackThen-iOS-Simulator.zip` | Unsigned iPhone app built for the simulator | Only the iOS Simulator on a Mac. Unzip it and drag `Back Then.app` onto a running simulator. It will not install on a real iPhone. |

A build for a real iPhone needs a paid Apple Developer account. With one, the
[App Store workflow](.github/workflows/app-store.yml) sends a signed build to
TestFlight. See [app-store/README.md](app-store/README.md).

### Publishing on Google Play

The Android package name is `com.njarrar.backthen`. Follow
[play-store/README.md](play-store/README.md): make an upload key, add it to GitHub
secrets, run the Play Store workflow, then fill in the Play Console from the files in
[play-store/](play-store). After the first upload by hand, the workflow can send new
bundles and store listing changes to Play by itself (step 9 of that guide).

### Publishing on the App Store

The iPhone bundle ID is `com.njarrar.backthen`. Follow
[app-store/README.md](app-store/README.md): join the Apple Developer Program, move the
project to your paid team, add the signing certificates and an App Store Connect API
key to GitHub secrets, then run the App Store workflow. Each run sends a new build to
TestFlight; from there you pick it for App Store review.

## How the code is laid out

The two apps share no code, but each has the same core logic, so they behave alike:
a day index that counts photos per day and year, the nearby-days search, and the
mosaic patterns.

```
lang/        one XML file per language, read by both apps
ios/BackThen/
  Core/      dates, day index, mosaic layout, language files
  Data/      PhotoKit, reminders, app state
  Views/     Today, calendar, viewer, Favorites, Albums, onboarding
ios/BackThenWidget/ the home screen widget (it shares Core/ with the app)
ios/BackThenTests/  unit tests
ios/scripts/        build step that copies lang/ into the app
android/app/src/main/java/com/njarrar/backthen/
  core/      the same core logic, with unit tests
  data/      MediaStore, reminders, saved state
  ui/        Compose screens
  widget/    the home screen widget
design/      the source design (open "On This Day.dc.html") and the Nunito, Tajawal and Vazirmatn font licenses
```

Debug builds accept a `scene` launch argument (`today`, `calendar`, `viewer`,
`favorites`, `album`) that fills the app with sample data. The Screenshots workflow
uses it, once in English and once in Arabic; release builds ignore it.

## Not built yet

- **Share an album as a link.** The design shows `backthen.app/a/...` links. That
  needs a server to host the photos, so for now photos share as files.
