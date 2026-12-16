package com.njarrar.backthen

import android.Manifest
import android.content.ContentUris
import android.graphics.Bitmap
import android.net.Uri
import android.os.Build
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
    private val made = mutableListOf<String>()

    @get:Rule
    val permissions: GrantPermissionRule = if (Build.VERSION.SDK_INT >= 33) {
        GrantPermissionRule.grant(Manifest.permission.READ_MEDIA_IMAGES, Manifest.permission.POST_NOTIFICATIONS)
    } else {
        GrantPermissionRule.grant(Manifest.permission.READ_EXTERNAL_STORAGE)
    }

    private fun shell(cmd: String): String =
        instr.uiAutomation.executeShellCommand(cmd).let { pfd ->
            android.os.ParcelFileDescriptor.AutoCloseInputStream(pfd).bufferedReader().use { it.readText() }
        }

    /**
     * A small photo in the library, as a camera would leave one. The shell copies it in, so the
     * app does not own it: Android asks before trashing a photo the app doesn't own, which is the
     * case for every real photo.
     */
    private fun addPhoto(): Uri {
        val name = "delete-test-${System.nanoTime()}.jpg"
        val staged = java.io.File(ctx.getExternalFilesDir(null), name)
        staged.outputStream().use { out ->
            Bitmap.createBitmap(16, 16, Bitmap.Config.ARGB_8888).compress(Bitmap.CompressFormat.JPEG, 90, out)
        }
        val path = "/sdcard/Pictures/DeleteTest/$name"
        shell("mkdir -p /sdcard/Pictures/DeleteTest")
        shell("cp ${staged.absolutePath} $path")
        staged.delete()
        made += path
        shell("content call --uri content://media/ --method scan_volume --arg external_primary")
        val projection = arrayOf(MediaStore.Images.Media._ID)
        val sel = "${MediaStore.Images.Media.DISPLAY_NAME} = ?"
        repeat(20) {
            ctx.contentResolver.query(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, projection, sel, arrayOf(name), null)?.use { c ->
                if (c.moveToFirst()) return ContentUris.withAppendedId(MediaStore.Images.Media.EXTERNAL_CONTENT_URI, c.getLong(0))
            }
            Thread.sleep(500)
        }
        throw AssertionError("The test photo never showed up in the library")
    }

    @After fun cleanUp() {
        made.forEach { shell("rm -f $it") }
        if (made.isNotEmpty()) shell("content call --uri content://media/ --method scan_volume --arg external_primary")
    }

    private fun photoFor(uri: Uri) =
        Photo("d:${ContentUris.parseId(uri)}", PhotoSource.DEVICE, uri.toString(), 16, 16, System.currentTimeMillis())

    /**
     * Asks Android to trash [uris] from the app's own screen, then taps Allow ([allow]) or Deny
     * in its dialog, found by its words or else by the dialog's own button id.
     */
    private fun trashAndTap(uris: List<Uri>, allow: Boolean) {
        val button = if (allow) "allow" else "deny"
        val id = if (allow) "android:id/button1" else "android:id/button2"
        ActivityScenario.launch(MainActivity::class.java).use { scenario ->
            scenario.onActivity { activity ->
                val request = MediaStore.createTrashRequest(ctx.contentResolver, uris, true)
                activity.startIntentSenderForResult(request.intentSender, 7, null, 0, 0, 0)
            }
            // A slow CI emulator can put up "Pixel Launcher isn't responding" over everything:
            // tap Wait on it and look again.
            var choice: androidx.test.uiautomator.UiObject2? = null
            val until = System.currentTimeMillis() + 30_000
            while (choice == null && System.currentTimeMillis() < until) {
                device.findObject(By.res("android:id/aerr_wait"))?.click()
                choice = device.wait(Until.findObject(By.text(Pattern.compile(button, Pattern.CASE_INSENSITIVE))), 3_000)
                    ?: device.findObject(By.res(id))?.takeIf { device.findObject(By.res("android:id/aerr_wait")) == null }
            }
            if (choice == null) {
                // Say what was on screen, so a failure in CI can be read without a phone.
                val dump = java.io.ByteArrayOutputStream().also { device.dumpWindowHierarchy(it) }.toString()
                val seen = Regex("""(text|package|resource-id)="([^"]+)"""").findAll(dump)
                    .map { "${it.groupValues[1]}=${it.groupValues[2]}" }.distinct().take(60).joinToString("; ")
                throw AssertionError("Android's trash dialog showed no $button button. On screen: $seen")
            }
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
        trashAndTap(listOf(a, b), allow = true)
        assertFalse("First photo should be in the trash", stillThere(a))
        assertFalse("Second photo should be in the trash", stillThere(b))
    }

    @Test fun denyKeepsPhoto() {
        val a = addPhoto()
        trashAndTap(listOf(a), allow = false)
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
