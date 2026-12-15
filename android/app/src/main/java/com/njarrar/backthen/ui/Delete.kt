package com.njarrar.backthen.ui

import android.app.Activity
import android.net.Uri
import android.os.Build
import android.provider.MediaStore
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.IntentSenderRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.platform.LocalContext
import com.njarrar.backthen.AppViewModel
import com.njarrar.backthen.ToastKind
import com.njarrar.backthen.core.L
import com.njarrar.backthen.core.Photo

/**
 * Delete moves photos to the phone's trash, which came with Android 11. Older phones can
 * only delete for good, so they get no Delete button.
 */
val canDeletePhotos: Boolean get() = Build.VERSION.SDK_INT >= Build.VERSION_CODES.R

/** Moving photos to the trash: [start] asks Android, [busy] is true while its dialog is up. */
class PhotoTrasher(val start: (List<Photo>) -> Unit, val busy: Boolean)

/**
 * Asks Android to move photos to the trash. Android shows its own dialog; once the user
 * allows it, the photos leave favorites and albums and [onTrashed] gets their keys.
 * Denying changes nothing.
 */
@Composable
fun rememberPhotoTrasher(vm: AppViewModel, onTrashed: (Set<String>) -> Unit = {}): PhotoTrasher {
    val context = LocalContext.current
    var pending by remember { mutableStateOf<List<Photo>>(emptyList()) }
    val done by rememberUpdatedState(onTrashed)
    val launcher = rememberLauncherForActivityResult(ActivityResultContracts.StartIntentSenderForResult()) { result ->
        val photos = pending
        pending = emptyList()
        if (result.resultCode == Activity.RESULT_OK && photos.isNotEmpty()) {
            val keys = photos.mapTo(HashSet()) { it.key }
            vm.forgetPhotos(keys)
            vm.showToast(L.s("toast_moved_trash"))
            done(keys)
        }
    }
    val start = remember(launcher, context) {
        { photos: List<Photo> ->
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R && photos.isNotEmpty() && pending.isEmpty()) {
                runCatching {
                    val uris = photos.map { Uri.parse(it.uri) }
                    MediaStore.createTrashRequest(context.contentResolver, uris, true)
                }.onSuccess { request ->
                    pending = photos
                    runCatching { launcher.launch(IntentSenderRequest.Builder(request.intentSender).build()) }
                        .onFailure {
                            pending = emptyList()
                            vm.showToast(L.s("toast_delete_failed"), ToastKind.Error)
                        }
                }.onFailure {
                    vm.showToast(L.s("toast_delete_failed"), ToastKind.Error)
                }
            }
        }
    }
    return PhotoTrasher(start, pending.isNotEmpty())
}
