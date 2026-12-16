package com.njarrar.backthen.core

/** The parts of deleting photos that need no Android, so tests can run them. */
object PhotoDelete {
    /**
     * Where the viewer goes after the [removed] photos leave the set while it shows [current]:
     * the photo that now sits in its place, or the one before when the last went. Null when
     * no photo is left.
     */
    fun nextIndex(keys: List<String>, current: Int, removed: Set<String>): Int? {
        val left = keys.count { it !in removed }
        if (left == 0) return null
        val before = keys.take(current.coerceIn(0, keys.size)).count { it !in removed }
        return minOf(before, left - 1)
    }

    /** Favorites and albums without the given photos. Albums stay, even when empty. */
    fun forget(removed: Set<String>, favorites: List<Photo>, albums: List<Album>): Pair<List<Photo>, List<Album>> {
        if (removed.isEmpty()) return favorites to albums
        val favs = favorites.filterNot { it.key in removed }
        val kept = albums.map { a ->
            if (a.photos.none { it.key in removed }) a else a.copy(photos = a.photos.filterNot { it.key in removed })
        }
        return favs to kept
    }

    /** The MediaStore id in a photo key such as "d:42", or null. */
    fun mediaId(key: String): Long? = key.removePrefix("d:").takeIf { key.startsWith("d:") }?.toLongOrNull()
}
