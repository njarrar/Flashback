package com.njarrar.backthen.core

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertNull
import kotlin.test.assertSame
import kotlin.test.assertTrue

class DeleteTest {
    private fun photo(id: Int) = Photo("d:$id", PhotoSource.DEVICE, "content://media/external/images/media/$id", 1, 1, 0L)

    @Test
    fun nextIndexAfterDelete() {
        val keys = listOf("a", "b", "c", "d", "e")
        // Shown photo goes: the next one takes its place.
        assertEquals(2, PhotoDelete.nextIndex(keys, 2, setOf("c")))
        // Last one goes: show the one before.
        assertEquals(3, PhotoDelete.nextIndex(keys, 4, setOf("e")))
        // First one goes.
        assertEquals(0, PhotoDelete.nextIndex(keys, 0, setOf("a")))
        // A photo before the shown one goes: stay on the same photo.
        assertEquals(1, PhotoDelete.nextIndex(keys, 2, setOf("a")))
        // Several go at once.
        assertEquals(1, PhotoDelete.nextIndex(keys, 3, setOf("b", "d", "e")))
        // Nothing left: close.
        assertNull(PhotoDelete.nextIndex(listOf("a"), 0, setOf("a")))
        assertNull(PhotoDelete.nextIndex(keys, 1, keys.toSet()))
        // Out of range index is clamped.
        assertEquals(3, PhotoDelete.nextIndex(keys, 9, setOf("e")))
    }

    @Test
    fun forgetDropsFromFavoritesAndAlbums() {
        val p = (1..4).map { photo(it) }
        val albums = listOf(
            Album("x", "X", listOf(p[0], p[1], p[2]), 0L),
            Album("y", "Y", listOf(p[1]), 0L),
            Album("z", "Z", listOf(p[2]), 0L),
        )
        val (favs, kept) = PhotoDelete.forget(setOf("d:2", "d:4"), listOf(p[3], p[0], p[1]), albums)
        assertEquals(listOf("d:1"), favs.map { it.key })
        assertEquals(listOf("x", "y", "z"), kept.map { it.id })
        assertEquals(listOf("d:1", "d:3"), kept[0].photos.map { it.key })
        assertTrue(kept[1].photos.isEmpty())
        // Untouched albums stay the same object, so nothing redraws for them.
        assertSame(albums[2], kept[2])
        // Nothing removed: unchanged.
        val same = PhotoDelete.forget(emptySet(), p, albums)
        assertSame(p, same.first)
        assertSame(albums, same.second)
    }

    @Test
    fun mediaIdFromKey() {
        assertEquals(42L, PhotoDelete.mediaId("d:42"))
        assertNull(PhotoDelete.mediaId("s:42"))
        assertNull(PhotoDelete.mediaId("d:abc"))
        assertNull(PhotoDelete.mediaId("42"))
    }
}
