package com.njarrar.backthen.core

import android.content.Context
import android.util.Log
import java.util.Locale

@Volatile private var cachedAvailable: List<String>? = null
@Volatile private var loadedKey: Pair<String, String>? = null

/**
 * Picks the app's language from the phone's settings and loads its file. The files in
 * `lang/` at the top of the repo are packed into the app as assets (see build.gradle.kts).
 */
fun startLanguage(context: Context, only: String? = null) {
    val assets = context.assets
    val available = cachedAvailable
        ?: assets.list("").orEmpty().filter { it.endsWith(".xml") }.map { it.removeSuffix(".xml") }
            .also { if (it.isNotEmpty()) cachedAvailable = it }
    val locales = context.resources.configuration.locales
    val phone = (0 until locales.size()).map { locales[it].toLanguageTag() }
    val (code, tag) = if (only != null) {
        L.pick(listOf(only), available)
    } else {
        L.pick(phone, available, languageChoice(context), locales.takeIf { it.size() > 0 }?.get(0)?.country)
    }
    val key = code to tag
    if (loadedKey == key && L.english.strings.isNotEmpty() && L.lang.code == code) return
    fun load(c: String) = runCatching { assets.open("$c.xml").use { Strings.parse(c, it) } }
        .onFailure { Log.w("Flashback", "Could not read lang/$c.xml", it) }
        .getOrNull()
    val english = load("en") ?: Strings("en")
    L.use(english, if (code == "en") english else load(code) ?: english, Locale.forLanguageTag(tag))
    // Only remember a good load, so the next call tries again after a failure.
    loadedKey = if (english.strings.isNotEmpty()) key else null
}

private const val CHOICE_FILE = "language"
private const val CHOICE_KEY = "choice"

/** The language picked in Settings, such as "de", or "" to follow the phone. */
fun languageChoice(context: Context): String =
    context.getSharedPreferences(CHOICE_FILE, Context.MODE_PRIVATE).getString(CHOICE_KEY, "").orEmpty()

/** Saves the language picked in Settings and loads it. The screen must restart to draw in it. */
fun setLanguageChoice(context: Context, code: String) {
    context.getSharedPreferences(CHOICE_FILE, Context.MODE_PRIVATE).edit().putString(CHOICE_KEY, code).commit()
    startLanguage(context)
}

@Volatile private var cachedChoices: List<Pair<String, String>>? = null

/** Every language in the app with its own name for itself ("Deutsch", "العربية"), for Settings. */
fun languageChoices(context: Context): List<Pair<String, String>> = cachedChoices
    ?: readLanguageChoices(context).also { if (it.isNotEmpty()) cachedChoices = it }

private fun readLanguageChoices(context: Context): List<Pair<String, String>> {
    val assets = context.assets
    val codes = cachedAvailable
        ?: assets.list("").orEmpty().filter { it.endsWith(".xml") }.map { it.removeSuffix(".xml") }
    return codes.sorted().map { code ->
        val name = runCatching { assets.open("$code.xml").use { Strings.parse(code, it) }.name }.getOrNull().orEmpty()
        code to name.ifBlank { code }
    }
}
