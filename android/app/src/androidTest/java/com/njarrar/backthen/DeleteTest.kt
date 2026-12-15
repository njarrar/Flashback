package com.njarrar.backthen

import android.Manifest
import android.content.ContentUris
import android.content.ContentValues
import android.graphics.Bitmap
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.provider.MediaStore
import androidx.annotation.RequiresApi
import androidx.lifecycle.ViewModelProvider
import androidx.test.core.app.ActivityScenario
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.filters.SdkSuppress
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.rule.GrantPermissionRule
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until
import com.njarrar.backthen.core.Photo
import com.njarrar.backthen.core.PhotoSource
import com.njarrar.backthen.data.DeviceLibrary
import kotlinx.coroutines.runBlocking
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import java.util.regex.Pattern

/**
 * Delete goes through Android's own trash dialog. These tests tap that dialog the way a
 * person does, then check the photo really left (or stayed in) the library and that the app
 * drops a trashed photo from favorites and albums.
 */
@RunWith(AndroidJUnit4::class)
@SdkSuppress(minSdkVersion = 30)
@RequiresApi(Build.VERSION_CODES.R)
class DeleteTest {
    private val instr = InstrumentationRegistry.getInstrumentation()
    private val ctx = instr.targetContext
    private val device = UiDevice.getInstance(instr)
    private val made = mutableListOf<Uri>()

    @get:Rule
    val permissions: GrantPermissionRule = if (Build.VERSION.SDK_INT >= 33) {
        GrantPermissionRule.grant(Manifest.permission.READ_MEDIA_IMAGES, Manifest.permission.POST_NOTIFICATIONS)
    } else {
        GrantPermissionRule.grant(Manifest.permission.READ_EXTERNAL_STORAGE)
    }

    /** A small photo in the library, as a camera would leave one. */
    private fun addPhoto(): Uri {
        val values = ContentValues().apply {
            put(MediaStore.Images.Media.DISPLAY_NAME, "delete-test-${System.nanoTime()}.jpg")
            put(MediaStore.Images.Media.MIME_TYPE, "image/jpeg")
            put(MediaStore.Images.Media.RELATIVE_PATH, "Pictures/DeleteTest")
            put(MediaStore.Images.Media.IS_PENDING, 1)
        }
        val resolver = ctx.contentResolver
        val uri = resolver.insert(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, values)!!
        resolver.openOutputStream(uri)!!.use { out ->
            Bitmap.createBitmap(16, 16, Bitmap.Config.ARGB_8888).compress(Bitmap.CompressFormat.JPEG, 90, out)
        }
        resolver.update(uri, ContentValues().apply { put(MediaStore.Images.Media.IS_PENDING, 0) }, null, null)
        made += uri
        return uri
    }

    @After fun cleanUp() {
        val args = Bundle().apply { putInt(MediaStore.QUERY_ARG_MATCH_TRASHED, MediaStore.MATCH_INCLUDE) }
        made.forEach { uri -> runCatching { ctx.contentResolver.delete(uri, args) } }
    }

    private fun photoFor(uri: Uri) =
        Photo("d:${ContentUris.parseId(uri)}", PhotoSource.DEVICE, uri.toString(), 16, 16, System.currentTimeMillis())

    /** Asks Android to trash [uris] from the app's own screen, then taps [button] in its dialog. */
    private fun trashAndTap(uris: List<Uri>, button: String) {
        ActivityScenario.launch(MainActivity::class.java).use { scenario ->
            scenario.onActivity { activity ->
                val request = MediaStore.createTrashRequest(ctx.contentResolver, uris, true)
                activity.startIntentSenderForResult(request.intentSender, 7, null, 0, 0, 0)
            }
            val choice = device.wait(Until.findObject(By.text(Pattern.compile(button, Pattern.CASE_INSENSITIVE))), 15_000)
            assertNotNull("Android's trash dialog showed no $button button", choice)
            choice.click()
            device.waitForIdle(3_000)
            Thread.sleep(1_000)
        }
    }

    private fun stillThere(uri: Uri): Boolean = runBlocking {
        val id = ContentUris.parseId(uri)
        val found = DeviceLibrary(ctx).existingIds(listOf(id))
        assertNotNull("The library could not be read", found)
        id in found!!
    }

    @Test fun allowMovesPhotosToTrash() {
        val a = addPhoto()
        val b = addPhoto()
        assertTrue(stillThere(a) && stillThere(b))
        trashAndTap(listOf(a, b), "allow")
        assertFalse("First photo should be in the trash", stillThere(a))
        assertFalse("Second photo should be in the trash", stillThere(b))
    }

    @Test fun denyKeepsPhoto() {
        val a = addPhoto()
        trashAndTap(listOf(a), "deny")
        assertTrue("A denied delete must keep the photo", stillThere(a))
    }

    @Test fun trashedPhotoLeavesFavoritesAndAlbums() {
        val a = addPhoto()
        val b = addPhoto()
        val pa = photoFor(a)
        val pb = photoFor(b)
        ActivityScenario.launch(MainActivity::class.java).use { scenario ->
            scenario.onActivity { activity ->
                val vm = ViewModelProvider(activity)[AppViewModel::class.java]
                vm.toggleFavorite(pa)
                vm.toggleFavorite(pb)
                val album = vm.createAlbum("Delete test", listOf(pa, pb))
                vm.forgetPhotos(setOf(pa.key))
                val s = vm.saved.value
                assertEquals(listOf(pb.key), s.favorites.map { it.key })
                assertEquals(listOf(pb.key), s.albums.first { it.id == album.id }.photos.map { it.key })
                // Leave the app's saved state as it was.
                vm.forgetPhotos(setOf(pb.key))
                vm.deleteAlbum(album.id)
            }
        }
    }
}
