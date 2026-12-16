import Foundation

/// The parts of deleting photos that need no PhotoKit, so tests can run them.
enum PhotoDelete {
    /// Where the viewer goes after the `removed` photos leave the set while it shows `current`:
    /// the photo that now sits in its place, or the one before when the last went. Nil when
    /// no photo is left.
    static func nextIndex(keys: [String], current: Int, removed: Set<String>) -> Int? {
        let left = keys.filter { !removed.contains($0) }
        guard !left.isEmpty else { return nil }
        let before = keys.prefix(min(max(current, 0), keys.count)).filter { !removed.contains($0) }.count
        return min(before, left.count - 1)
    }

    /// Favorites and albums without the given photos. Albums stay, even when empty.
    static func forget(_ removed: Set<String>, favorites: [Photo], albums: [Album]) -> (favorites: [Photo], albums: [Album]) {
        guard !removed.isEmpty else { return (favorites, albums) }
        let favs = favorites.filter { !removed.contains($0.key) }
        let kept = albums.map { album in
            var a = album
            a.photos.removeAll { removed.contains($0.key) }
            return a
        }
        return (favs, kept)
    }
}
