import CoreText
import SwiftUI
import UIKit
import XCTest
@testable import Back_Then

/// Checks the files in lang/ and how the app reads them.
final class LangTests: XCTestCase {
    private let saved = (L.lang, L.locale)

    override func tearDown() {
        L.use(saved.0, locale: saved.1)
    }

    private func load(_ code: String) throws -> Strings {
        try XCTUnwrap(L.load(code), "lang/\(code).xml is missing from the app or does not parse")
    }

    private func slots(_ text: String) -> Set<String> {
        let re = try! NSRegularExpression(pattern: "\\{(\\w+)\\}")
        let ns = text as NSString
        return Set(re.matches(in: text, range: NSRange(location: 0, length: ns.length)).map { ns.substring(with: $0.range(at: 1)) })
    }

    func testAppShipsEveryLanguage() {
        XCTAssertEqual(Set(L.available), ["ar", "bn", "de", "en", "es", "fa", "fr", "hi", "id", "it", "ja", "ko", "pt", "ru", "tr", "ur", "vi", "zh", "zh-Hant"])
        // The build step makes an .lproj folder per language, which is what tells iOS the app speaks it.
        for code in ["ar", "bn", "de", "en", "es", "fa", "fr", "hi", "id", "it", "ja", "ko", "pt", "ru", "tr", "ur", "vi", "zh-Hans", "zh-Hant"] {
            XCTAssertTrue(Bundle.main.localizations.contains(code), "no \(code).lproj in the app")
        }
    }

    func testEveryLanguageHasEveryWordWithTheSameSlots() throws {
        let en = try load("en")
        XCTAssertGreaterThan(en.strings.count, 100)
        for code in L.available where code != "en" {
            let lang = try load(code)
            XCTAssertFalse(lang.name.isEmpty, "\(code) has no name")
            for (key, text) in en.strings {
                let t = try XCTUnwrap(lang.strings[key], "\(code) is missing \(key)")
                XCTAssertFalse(t.trimmingCharacters(in: .whitespaces).isEmpty, "\(code) \(key) is empty")
                XCTAssertEqual(slots(t), slots(text), "\(code) \(key) has different {slots}")
            }
            XCTAssertEqual(Set(lang.strings.keys).subtracting(en.strings.keys), [], "\(code) has words English does not")
            XCTAssertEqual(Set(lang.plurals.keys).subtracting(en.plurals.keys), [], "\(code) has plurals English does not")
            for (key, forms) in en.plurals {
                let mine = try XCTUnwrap(lang.plurals[key], "\(code) is missing plurals \(key)")
                XCTAssertNotNil(mine["other"], "\(code) \(key) has no 'other' form")
                let required: [String] = switch code {
                case "ar": key == "ago_years" ? ["one", "two", "few", "many", "other"] : ["zero", "one", "two", "few", "many", "other"]
                case "es", "fr", "pt", "ur", "bn", "fa", "hi", "de", "it", "tr": ["one", "other"]
                case "ru": ["one", "few", "many", "other"]
                case "zh", "zh-Hant", "ja", "ko", "vi", "id": ["other"]
                default: ["other"]
                }
                for req in required {
                    XCTAssertNotNil(mine[req], "\(code) \(key) is missing required CLDR form '\(req)'")
                }
                let allowed = slots(forms["other"] ?? "")
                for (form, t) in mine {
                    XCTAssertTrue(slots(t).isSubset(of: allowed), "\(code) \(key) \(form) has unknown {slots}")
                }
            }
        }
    }

    func testDirectionMatchesTheLanguage() throws {
        for code in L.available {
            let lang = try load(code)
            let rtl = Locale.Language(identifier: code).characterDirection == .rightToLeft
            XCTAssertEqual(lang.rtl, rtl, "\(code) dir is wrong")
        }
        let ar = try load("ar")
        XCTAssertTrue(ar.rtl)
        XCTAssertTrue(ar.arabicScript)
    }

    func testArabicPluralForms() {
        let cases: [(Int, String)] = [(0, "zero"), (1, "one"), (2, "two"), (3, "few"), (10, "few"), (11, "many"),
                                      (99, "many"), (100, "other"), (102, "other"), (103, "few"), (111, "many")]
        for (n, form) in cases { XCTAssertEqual(pluralForm(n, language: "ar"), form, "ar \(n)") }
        XCTAssertEqual(pluralForm(0, language: "fr"), "one")
        XCTAssertEqual(pluralForm(2, language: "fr"), "other")
        XCTAssertEqual(pluralForm(1, language: "es"), "one")
        XCTAssertEqual(pluralForm(0, language: "en"), "other")
    }

    func testArabicWords() throws {
        // Plain "ar" uses Western digits on iOS; the phone's digit choice comes in the locale.
        L.use(try load("ar"), locale: Locale(identifier: "ar"))
        XCTAssertEqual(L.p("photos", 5), "5 صور")
        L.use(try load("ar"), locale: Locale(identifier: "ar_SA@numbers=arab"))
        XCTAssertEqual(L.p("photos", 1), "صورة واحدة")
        XCTAssertEqual(L.p("photos", 2), "صورتان")
        XCTAssertEqual(L.p("photos", 5), "٥ صور")
        XCTAssertEqual(L.p("photos", 25), "٢٥ صورة")
        XCTAssertEqual(L.num(2021), "٢٠٢١")
        XCTAssertEqual(L.s("tab_today"), "اليوم")
        XCTAssertTrue(MonthDay(month: 9, day: 16).label.contains("أكتوبر"))
    }

    func testEnglishWordsAndSlots() throws {
        L.use(try load("en"), locale: Locale(identifier: "en_US"))
        XCTAssertEqual(L.s("photos_from_years", ["photos": L.p("photos", 1), "years": L.p("years", 3)]), "1 photo from 3 years")
        XCTAssertEqual(L.s("photos_from_years", ["photos": "{years}", "years": "3 years"]), "{years} from 3 years")
        XCTAssertEqual(L.num(2021), "2021")
        XCTAssertEqual(MonthDay(month: 1, day: 29).label, "February 29")
        XCTAssertEqual(agoLabel(2020, thisYear: 2026), "6 years ago")
        XCTAssertEqual(agoLabel(2025, thisYear: 2026), "1 year ago")
    }

    func testFrenchAndSpanish() throws {
        L.use(try load("fr"), locale: Locale(identifier: "fr_FR"))
        XCTAssertEqual(L.p("photos", 0), "0 photo")
        XCTAssertEqual(L.p("photos", 2), "2 photos")
        XCTAssertEqual(MonthDay(month: 9, day: 16).label, "16 octobre")
        L.use(try load("es"), locale: Locale(identifier: "es_ES"))
        XCTAssertEqual(L.p("years", 1), "1 año")
        XCTAssertEqual(L.p("years", 4), "4 años")
    }

    func testPortugueseAndChinese() throws {
        L.use(try load("pt"), locale: Locale(identifier: "pt_BR"))
        XCTAssertEqual(L.p("photos", 0), "0 fotos")
        XCTAssertEqual(L.p("photos", 1), "1 foto")
        XCTAssertEqual(L.p("photos", 2), "2 fotos")
        XCTAssertEqual(L.p("ago_years", 3), "Há 3 anos")
        XCTAssertEqual(MonthDay(month: 9, day: 16).label, "16 de outubro")
        L.use(try load("zh"), locale: Locale(identifier: "zh_Hans_CN"))
        XCTAssertEqual(L.p("photos", 1), "1 张照片")
        XCTAssertEqual(L.p("ago_years", 3), "3 年前")
        XCTAssertEqual(MonthDay(month: 9, day: 16).label, "10月16日")
        XCTAssertEqual(L.pick(preferred: ["zh-Hans-CN"], available: L.available).code, "zh")
        XCTAssertEqual(L.pick(preferred: ["pt-BR"], available: L.available).code, "pt")
    }

    func testUrduBengaliPersianHindi() throws {
        L.use(try load("ur"), locale: Locale(identifier: "ur_PK"))
        XCTAssertEqual(L.p("photos", 1), "1 تصویر")
        XCTAssertEqual(L.p("photos", 3), "3 تصاویر")
        XCTAssertEqual(L.s("tab_today"), "آج")
        L.use(try load("fa"), locale: Locale(identifier: "fa_IR@numbers=arabext"))
        // Persian uses "one" for 0 and 1, and Persian digits.
        XCTAssertEqual(pluralForm(0, language: "fa"), "one")
        XCTAssertEqual(L.p("ago_years", 3), "۳ سال پیش")
        XCTAssertEqual(L.num(2021), "۲۰۲۱")
        L.use(try load("hi"), locale: Locale(identifier: "hi_IN"))
        XCTAssertEqual(L.p("years", 4), "4 साल")
        XCTAssertEqual(L.s("tab_today"), "आज")
        L.use(try load("bn"), locale: Locale(identifier: "bn_BD"))
        XCTAssertEqual(L.s("tab_today"), "আজ")
        for code in ["ur", "fa"] {
            let lang = try load(code)
            XCTAssertTrue(lang.rtl && lang.arabicScript, "\(code) should be right to left in Arabic script")
            XCTAssertEqual(lang.font, "vazirmatn", "\(code) needs Vazirmatn")
        }
        for code in ["hi", "bn"] {
            let lang = try load(code)
            XCTAssertFalse(lang.rtl || lang.arabicScript, "\(code) should be left to right")
        }
        XCTAssertEqual(L.pick(preferred: ["ur-PK"], available: L.available).code, "ur")
        XCTAssertEqual(L.pick(preferred: ["bn-BD"], available: L.available).code, "bn")
        XCTAssertEqual(L.pick(preferred: ["fa-IR"], available: L.available).code, "fa")
        XCTAssertEqual(L.pick(preferred: ["hi-IN"], available: L.available).code, "hi")
    }

    func testNewLanguages1_32() throws {
        L.use(try load("de"), locale: Locale(identifier: "de_DE"))
        XCTAssertEqual(L.p("ago_years", 3), "Vor 3 Jahren")
        L.use(try load("ru"), locale: Locale(identifier: "ru_RU"))
        XCTAssertEqual(L.p("years", 1), "1 год")
        XCTAssertEqual(L.p("years", 3), "3 года")
        XCTAssertEqual(L.p("years", 5), "5 лет")
        XCTAssertEqual(L.p("ago_years", 21), "21 год назад")
        L.use(try load("ja"), locale: Locale(identifier: "ja_JP"))
        XCTAssertEqual(L.p("ago_years", 3), "3年前")
        L.use(try load("zh-Hant"), locale: Locale(identifier: "zh_TW"))
        XCTAssertEqual(L.s("settings"), "設定")
        XCTAssertEqual(L.pick(preferred: ["zh-TW"], available: L.available).tag, "zh-TW")
    }

    /// Nunito draws German, Turkish, Vietnamese and Russian letters in every weight.
    func testNunitoHasLatinExtendedVietnameseAndCyrillic() {
        Nunito.register()
        for name in ["Nunito-Regular", "Nunito-Medium", "Nunito-SemiBold", "Nunito-Bold", "Nunito-ExtraBold", "Nunito-Black"] {
            guard let font = UIFont(name: name, size: 16) else { XCTFail("\(name) is not in the app"); continue }
            let chars = Array("äöüß ğışİ ạầẩặếộờựđơư ёжщыэюя".utf16)
            var glyphs = [CGGlyph](repeating: 0, count: chars.count)
            XCTAssertTrue(CTFontGetGlyphsForCharacters(font as CTFont, chars, &glyphs, chars.count), "\(name) lacks letters")
        }
    }

    /// The app follows the phone's language, regional ones too, and falls back to English.
    func testPhoneLanguagePicksTheAppLanguage() {
        defer { L.start() }
        let cases = ["ur-PK": "ur", "bn-BD": "bn", "bn-IN": "bn", "fa-IR": "fa", "hi-IN": "hi",
                     "es-CU": "es", "es-419": "es", "ar-EG": "ar", "fr-CA": "fr", "pt-PT": "pt",
                     "zh-Hans-CN": "zh", "en-GB": "en", "de-DE": "de", "ja-JP": "ja", "sw-KE": "en",
                     "zh-TW": "zh-Hant", "zh-HK": "zh-Hant", "zh-Hant-TW": "zh-Hant", "zh-Hant-HK": "zh-Hant",
                     "zh-Hans-HK": "zh", "zh-CN": "zh", "ko-KR": "ko", "ru-RU": "ru", "tr-TR": "tr",
                     "id-ID": "id", "it-IT": "it", "vi-VN": "vi"]
        let englishKeys = Set(L.load("en")?.strings.keys.map { $0 } ?? [])
        XCTAssertFalse(englishKeys.isEmpty)
        for (tag, code) in cases {
            L.start(preferred: [tag])
            XCTAssertEqual(L.lang.code, code, tag)
            XCTAssertEqual(Set(L.lang.strings.keys), englishKeys, tag)
        }
        L.start(preferred: [])
        XCTAssertEqual(L.lang.code, "en")
    }

    /// A language picked in Settings wins over the phone's, keeps the phone's tag for it when
    /// there is one, and an empty or unknown choice follows the phone.
    func testChosenLanguageWinsOverThePhone() {
        let have = ["ar", "de", "en", "fr", "zh", "zh-Hant"]
        XCTAssertEqual(L.pick(preferred: ["fr-FR"], available: have, choice: "de", region: "US").code, "de")
        XCTAssertEqual(L.pick(preferred: ["fr-FR"], available: have, choice: "de", region: "US").tag, "de-US")
        XCTAssertEqual(L.pick(preferred: ["fr-FR", "ar-MA"], available: have, choice: "ar", region: "FR").tag, "ar-MA")
        XCTAssertEqual(L.pick(preferred: ["en-US"], available: have, choice: "zh-Hant", region: "US").code, "zh-Hant")
        XCTAssertEqual(L.pick(preferred: ["zh-TW"], available: have, choice: "zh", region: "TW").tag, "zh-TW")
        XCTAssertEqual(L.pick(preferred: ["fr-FR"], available: have, choice: "", region: "FR").code, "fr")
        XCTAssertEqual(L.pick(preferred: ["fr-FR"], available: have, choice: "xx", region: "FR").code, "fr")
        XCTAssertEqual(L.pick(preferred: [], available: have, choice: "en", region: nil).tag, "en")
    }

    /// Every language in the list has its own name, and the list covers every file.
    func testLanguageListNamesEveryLanguage() {
        XCTAssertEqual(L.choices.map(\.code), L.available)
        for lang in L.choices { XCTAssertNotEqual(lang.name, lang.code, lang.code) }
        XCTAssertEqual(L.choices.first { $0.code == "ar" }?.name, "العربية")
    }

    /// Picks every language in Settings and goes back to the phone's, the way a person does,
    /// drawing the welcome screen and Settings in each, with the reminder and widget words.
    @MainActor
    func testSwitchingEveryLanguageInSettings() throws {
        let before = L.choice
        defer {
            L.choice = before
            L.start()
        }
        L.choice = ""
        L.start()
        let phone = L.lang.code
        let englishKeys = Set(try load("en").strings.keys)
        let dir = FileManager.default.temporaryDirectory.appending(path: "lang-test-\(UUID().uuidString)")
        try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        defer { try? FileManager.default.removeItem(at: dir) }
        let store = AppStore(storageURL: dir.appending(path: "state.json"), persist: false)
        let window = UIWindow(frame: CGRect(x: 0, y: 0, width: 390, height: 844))
        let codes = L.choices.map(\.code)
        XCTAssertEqual(codes.count, 19)
        var switches = 0
        for code in codes + [""] + codes.reversed() + [""] {
            store.setLanguage(code)
            switches += 1
            XCTAssertEqual(store.langVersion, switches)
            XCTAssertEqual(L.choice, code)
            let expected = code.isEmpty ? phone : code
            XCTAssertEqual(L.lang.code, expected, code)
            XCTAssertEqual(Set(L.lang.strings.keys), englishKeys, code)
            XCTAssertEqual(L.lang.rtl, ["ar", "fa", "ur"].contains(expected), code)
            for word in [L.s("language"), L.s("language_phone"), L.s("settings")] {
                XCTAssertFalse(word.contains("_"), "\(code): shows a key: \(word)")
            }
            let md = MonthDay(month: 9, day: 16)
            let text = try XCTUnwrap(Reminders.text(for: md, years: [2024, 2019]), code)
            XCTAssertFalse(text.title.contains("reminder_") || text.body.contains("reminder_"), code)
            // The widget reads the same choice when it starts.
            L.start()
            XCTAssertEqual(L.lang.code, expected, "widget: \(code)")
            // Draw the app and Settings in this language, as the app does after a switch.
            let direction: LayoutDirection = L.lang.rtl ? .rightToLeft : .leftToRight
            for view in [AnyView(RootView()), AnyView(SettingsSheet())] {
                let host = UIHostingController(rootView: view
                    .id(store.langVersion)
                    .environment(store)
                    .environment(\.layoutDirection, direction)
                    .environment(\.locale, L.locale))
                window.rootViewController = host
                window.makeKeyAndVisible()
                host.view.setNeedsLayout()
                host.view.layoutIfNeeded()
                RunLoop.main.run(until: Date().addingTimeInterval(0.05))
            }
        }
        window.rootViewController = nil
        XCTAssertEqual(L.lang.code, phone)
    }

    /// Persian and Urdu letters that Tajawal lacks are all in Vazirmatn, in every weight.
    func testPersianFontHasPersianAndUrduLetters() {
        Nunito.register()
        for name in ["Vazirmatn-Regular", "Vazirmatn-Medium", "Vazirmatn-SemiBold", "Vazirmatn-Bold", "Vazirmatn-ExtraBold", "Vazirmatn-Black"] {
            let font = UIFont(name: name, size: 16)
            XCTAssertNotNil(font, "\(name) is not in the app")
            guard let font else { continue }
            let chars = Array("پچژگکیےٹڈڑںہھ ۲۰۲۱".utf16)
            var glyphs = [CGGlyph](repeating: 0, count: chars.count)
            XCTAssertTrue(CTFontGetGlyphsForCharacters(font as CTFont, chars, &glyphs, chars.count), "\(name) lacks Persian or Urdu letters")
        }
    }

    func testMissingWordsFallBackToEnglish() {
        var tiny = Strings(code: "ar")
        tiny.strings["tab_today"] = "اليوم"
        L.use(tiny, locale: Locale(identifier: "ar"))
        XCTAssertEqual(L.s("tab_today"), "اليوم")
        XCTAssertEqual(L.s("tab_favorites"), "Favorites")
    }

    func testPluralFallbackUsesEnglishRuleAndHandlesEdgeCases() {
        // French treats 0 as "one", so falling back to English must use English's "other" ("0 photos").
        let partialFr = Strings(code: "fr")
        L.use(partialFr, locale: Locale(identifier: "fr_FR"))
        XCTAssertEqual(L.p("photos", 0), "0 photos")
        XCTAssertEqual(L.p("photos", 1), "1 photo")
        XCTAssertEqual(pluralForm(0, language: "pt"), "other")
        XCTAssertEqual(pluralForm(1, language: "pt"), "one")
        XCTAssertEqual(pluralForm(0, language: "fr"), "one")
        XCTAssertEqual(pluralForm(2, language: "AR"), "two")
        XCTAssertEqual(pluralForm(Int.min, language: "en"), "other")
        XCTAssertEqual(L.fill("{foo {n}", ["n": 3]), "{foo 3")
    }

    func testPicksThePhoneLanguage() {
        let have = ["ar", "en", "es", "fr"]
        XCTAssertEqual(L.pick(preferred: ["ar-SA"], available: have).code, "ar")
        XCTAssertEqual(L.pick(preferred: ["ar-SA"], available: have).tag, "ar-SA")
        XCTAssertEqual(L.pick(preferred: ["de-DE", "fr-CA"], available: have).code, "fr")
        XCTAssertEqual(L.pick(preferred: ["de"], available: have).code, "en")
        XCTAssertEqual(L.pick(preferred: ["es_MX"], available: have).code, "es")
    }

    func testArabicFontHasArabicLetters() {
        Nunito.register()
        for name in ["Tajawal-Regular", "Tajawal-Medium", "Tajawal-Bold", "Tajawal-ExtraBold", "Tajawal-Black"] {
            let font = UIFont(name: name, size: 16)
            XCTAssertNotNil(font, "\(name) is not in the app")
            guard let font else { continue }
            let chars = Array("صورة ٢٠٢١".utf16)
            var glyphs = [CGGlyph](repeating: 0, count: chars.count)
            XCTAssertTrue(CTFontGetGlyphsForCharacters(font as CTFont, chars, &glyphs, chars.count), "\(name) lacks Arabic letters")
        }
    }

    /// Every word the Swift code asks for (app and widget) is in en.xml.
    func testEveryWordTheCodeUsesExists() throws {
        let en = try load("en")
        let iosRoot = URL(fileURLWithPath: #filePath).deletingLastPathComponent().deletingLastPathComponent()
        let appRoot = iosRoot.appending(path: "BackThen")
        try XCTSkipUnless(FileManager.default.fileExists(atPath: appRoot.path), "Source files unavailable on physical device")
        let roots = [appRoot, iosRoot.appending(path: "BackThenWidget")]
        var files: [URL] = []
        for root in roots {
            let found = FileManager.default.enumerator(at: root, includingPropertiesForKeys: nil)?
                .compactMap { $0 as? URL }.filter { $0.pathExtension == "swift" } ?? []
            files.append(contentsOf: found)
        }
        XCTAssertFalse(files.isEmpty)
        let call = try NSRegularExpression(pattern: "L\\.(s|p)\\(([^,)]*)")
        let word = try NSRegularExpression(pattern: "\"([a-z0-9_]+)\"")
        var seen = 0
        for file in files {
            let text = try String(contentsOf: file, encoding: .utf8)
            let ns = text as NSString
            for m in call.matches(in: text, range: NSRange(location: 0, length: ns.length)) {
                let kind = ns.substring(with: m.range(at: 1))
                let args = ns.substring(with: m.range(at: 2))
                let ans = args as NSString
                for w in word.matches(in: args, range: NSRange(location: 0, length: ans.length)) {
                    let key = ans.substring(with: w.range(at: 1))
                    seen += 1
                    if kind == "s" {
                        XCTAssertNotNil(en.strings[key], "\(file.lastPathComponent) uses \(key), not in en.xml")
                    } else {
                        XCTAssertNotNil(en.plurals[key], "\(file.lastPathComponent) uses plurals \(key), not in en.xml")
                    }
                }
            }
        }
        XCTAssertGreaterThan(seen, 80)
    }
    /// Every word, read through L.s and L.p as the screens read it, in every language the app ships.
    func testEveryWordShowsRealTextInEveryLanguage() throws {
        let en = try load("en")
        for code in L.available {
            let lang = try load(code)
            L.use(lang, locale: Locale(identifier: code))
            for key in en.strings.keys {
                XCTAssertNotEqual(L.s(key), key, "\(code) \(key) shows as its key")
            }
            for key in en.plurals.keys {
                for n in [0, 1, 2, 3, 11, 100] {
                    XCTAssertNotEqual(L.p(key, n), key, "\(code) plural \(key) for \(n) shows as its key")
                }
            }
        }
    }

    /// The daily reminder's text in every language: real words, every slot filled.
    func testReminderTextInEveryLanguage() throws {
        let en = try load("en")
        let keys = Array(en.strings.keys) + Array(en.plurals.keys)
        let day = MonthDay(month: 10, day: 22)
        for code in L.available {
            L.use(try load(code), locale: Locale(identifier: code))
            for years in [[2024], [2025, 2019], Array((2015...2025).reversed())] {
                let words = try XCTUnwrap(Reminders.text(for: day, years: years), "\(code) has no reminder text")
                for text in [words.title, words.body] {
                    XCTAssertFalse(text.contains("{"), "\(code) reminder has an unfilled slot: \(text)")
                    for key in keys where key.contains("_") {
                        XCTAssertFalse(text.contains(key), "\(code) reminder shows the key \(key)")
                    }
                }
            }
        }
    }
}
