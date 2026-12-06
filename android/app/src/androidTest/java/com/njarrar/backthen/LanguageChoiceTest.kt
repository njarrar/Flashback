package com.njarrar.backthen

import android.content.Intent
import androidx.test.core.app.ActivityScenario
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.njarrar.backthen.core.L
import com.njarrar.backthen.core.MonthDay
import com.njarrar.backthen.core.Strings
import com.njarrar.backthen.core.languageChoice
import com.njarrar.backthen.core.languageChoices
import com.njarrar.backthen.core.setLanguageChoice
import com.njarrar.backthen.core.startLanguage
import com.njarrar.backthen.data.reminderText
import com.njarrar.backthen.widget.TodayWidget
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import java.time.LocalDate

/**
 * The language picked in Settings: every language and back to the phone's, with the app
 * open, restarted and launched cold, and the reminder and widget words in each.
 */
@RunWith(AndroidJUnit4::class)
class LanguageChoiceTest {
    private val ctx = InstrumentationRegistry.getInstrumentation().targetContext
    private val english: Strings = ctx.assets.open("en.xml").use { Strings.parse("en", it) }
    private val rtl = setOf("ar", "fa", "ur")

    @After fun reset() {
        setLanguageChoice(ctx, "")
    }

    private fun looksLikeKey(text: String) =
        (english.strings.keys + english.plurals.keys).any { it.contains('_') && text.contains(it) }

    private fun checkWords(code: String) {
        assertTrue("$code: no words loaded", L.ready)
        assertEquals("$code: words missing", english.strings.keys, L.lang.strings.keys)
        assertEquals("$code: wrong direction", code in rtl, L.lang.rtl)
        for (s in listOf(L.s("language"), L.s("language_phone"), L.s("settings"))) {
            assertFalse("$code: shows a key: $s", looksLikeKey(s))
        }
        // The reminder and the widget load the language the same way when they run.
        startLanguage(ctx)
        assertEquals("$code: reminder and widget use another language", code, L.lang.code)
        val text = reminderText(MonthDay.of(LocalDate.of(2026, 10, 16)), listOf(2024, 2019))
        assertNotNull("$code: no reminder text", text)
        val (title, body) = text!!
        assertFalse("$code: reminder title shows a key: $title", looksLikeKey(title))
        assertFalse("$code: reminder body shows a key: $body", looksLikeKey(body))
    }

    @Test fun everyLanguageNamesItself() {
        val choices = languageChoices(ctx)
        assertEquals(19, choices.size)
        for ((code, name) in choices) assertTrue("$code has no name", name.isNotBlank() && name != code)
        assertEquals("العربية", choices.first { it.first == "ar" }.second)
    }

    @Test fun switchingEveryLanguageWithTheAppOpenNeverCrashes() {
        setLanguageChoice(ctx, "")
        val phone = L.lang.code
        val codes = languageChoices(ctx).map { it.first }
        ActivityScenario.launch<MainActivity>(Intent(ctx, MainActivity::class.java)).use { scenario ->
            for (code in codes + "" + codes.reversed() + "") {
                // What the Settings row does: save, load, refresh the widget, restart the screen.
                scenario.onActivity {
                    setLanguageChoice(it, code)
                    TodayWidget.refresh(it)
                }
                scenario.recreate()
                val expected = code.ifEmpty { phone }
                assertEquals(code, languageChoice(ctx))
                scenario.onActivity { assertEquals("$code: wrong language after restart", expected, L.lang.code) }
                checkWords(expected)
            }
        }
    }

    @Test fun pickedLanguageSurvivesAColdLaunch() {
        for (code in listOf("ar", "ur", "zh-Hant", "de")) {
            setLanguageChoice(ctx, code)
            ActivityScenario.launch<MainActivity>(Intent(ctx, MainActivity::class.java)).use { scenario ->
                scenario.onActivity { assertEquals(code, L.lang.code) }
                scenario.recreate()
                scenario.onActivity { assertEquals(code, L.lang.code) }
            }
            checkWords(code)
        }
    }
}
