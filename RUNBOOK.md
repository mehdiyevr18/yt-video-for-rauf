# Sonsuz Hikâye — automatic episode run

Owner: **Rauf** (writes in Azerbaijani; talk to him only in Azerbaijani). Series: **"Kayıp Haritanın Sırrı"**, 48 Turkish animated YouTube Shorts on the channel **sonsuzhikaye**. Rauf asked for this to run **without asking him**: make the next episodes, upload them, schedule them. Tell him only (a) when something fails and needs him, and (b) once, when all 48 episodes are uploaded and scheduled.

Repo layout: `RUNBOOK.md` (this), `plan.md` (48-episode map), `progress.json` (state), `voice.md` (voice profile), `kit/` (code, engine, art, voice reference), `videos/` (temporary upload folder, normally empty).

## 0. Decide what to make this run

**Windsor.ai is on the free trial: only 1 YouTube upload per day (the day resets at midnight Pacific = 08:00 UTC).** So every run uploads at most ONE video.

**0a. Standalone queue first (Rauf's order, 2026-12-17).** Read `standalone/queue.json`. If any item has `status: "pending"`, this run uploads ONLY the first pending item and makes no serial episode:
- push nothing new: the mp4 is already in the repo at `item.file`; its public link is `https://raw.githubusercontent.com/mehdiyevr18/yt-video-for-rauf/main/<item.file>`.
- youtube_upload_video with the item's title, description, tags, category_id, `made_for_kids false`, `privacy_status "private"`, `publish_at` = today 16:00 Europe/Istanbul (+03:00) if that is at least 2 hours away, otherwise tomorrow 16:00.
- on success: set the item's `status` to `uploaded`, add `video_id` and `publish_at`, `git rm` the mp4, commit, push. Then stop the run (no message to Rauf).
- If the upload is refused for the daily limit, stop quietly; the next run tries again.
Only when no item is pending does the serial continue below.

**0b. Serial.**

Read `progress.json`.
- If `last_episode` is 48: every episode exists. If `series_finished_notified` is false, send Rauf the finish message (step 8) with push, set it true, commit, push. Then stop.
- If `pending_built` holds an already-built episode, upload that one (rebuild it with build_ep.py if the mp4 is gone). Otherwise make exactly ONE new episode this run (the free plan cannot upload more).
- **While on the free plan: one episode a day at 19:00 Europe/Istanbul (+03:00).** The slot is the first 19:00 that is at least 2 hours from now and later than the last scheduled episode. (If Rauf upgrades Windsor so more uploads go through, go back to two a day, 13:00 and 19:00, keeping about one week queued.)

## 1. Set up (every run starts with an empty machine)

```
REPO=/home/claude/yt-video-for-rauf
mkdir -p /home/claude/ep1 /home/claude/ep2 /home/claude/eps/vo /home/claude/studio/art_common /home/claude/out ~/.claude/youtube
cp $REPO/kit/ep1/* /home/claude/ep1/ ; cp $REPO/kit/ep2/* /home/claude/ep2/ ; cp -r $REPO/kit/eps/* /home/claude/eps/
cp $REPO/kit/art_common/*.png /home/claude/studio/art_common/
cp $REPO/voice.md ~/.claude/youtube/voice.md
pip install --break-system-packages -q cairocffi faster-whisper librosa soundfile opencv-python-headless pillow scipy num2words
pip install --break-system-packages -q chatterbox-tts --extra-index-url https://download.pytorch.org/whl/cpu
```
The voice model downloads from huggingface.co. If a download is refused, stop and tell Rauf which host failed (step 8, failure).

## 2. Write each episode (Turkish)

Read `plan.md` and the last entries of `progress.json` → `episodes`. Episode N must continue **exactly** from episode N-1's `ending`.

Format (proven on this channel's analytics — keep all of it):
- **Line `H00` = the hook, spoken from 0.0 s.** One standalone sentence a stranger understands with no context, the most shocking fact of the episode (e.g. "Karanlıktaki adam, harita için bana bir servet teklif etti."). Plus `HOOK_TEXT`: 2–3 word on-screen text in capitals (Turkish İ/I), shown 0–2.4 s.
- Then 7–10 lines `L01…` (Kuzgun's spoken lines are `K..`). **Deniz narrates in first person, past tense**; others are reported by Deniz, except Kuzgun.
- **Total 24–28 seconds.** Short sentences (2–7 words), a new picture every 2–3 s.
- **Last line = cliffhanger** for the next episode. Never resolve the main question early.
- TTS-safe words: write numbers as words; avoid "cilt" (use "kitabın cildi"), "vitrinin camında" (use "camda").

## 3. Voice

Write `/home/claude/eps/job_N.json`: keys `eN_H00`, `eN_L01`, …; each value a list of parts `{"t": text, "ex": 0.6, "cfg": 0.5, "pause": 0.3, "seeds": [1,2,3,4], "ref": "/home/claude/eps/deniz_ref.wav"}`. Run **one voicing process at a time** (~6 GB RAM):
`cd /home/claude/eps && TTS_OK=0.95 nohup python3 /home/claude/ep1/tts_seg.py job_N.json vo > tts_N.log 2>&1 &` and poll. If it dies (out of memory), start it again: it skips finished lines. A chosen score under 0.9 (not just digits vs words) means an unclear line: rephrase and voice again.
Kuzgun lines: the build applies the villain filter automatically to `K..` lines.

## 4. Art

Reuse `/home/claude/studio/art_common/*.png` wherever it fits (list it). Draw only new scenes, with a new `/home/claude/ep1/draw_epN.py` built on `draw.py`, `draw2.py`, `chars.py`, `draw_eps.py` (2× resolution, output to art_common). Fixed looks: **Deniz** yellow scarf, green coat, dark bob; **Emre** red jacket, curly hair; **Leyla** round glasses, purple coat, shoulder bag; **Kuzgun** black long coat, hat, silver ring, face in shadow; **İsmail Usta** only in photos. Flat 2D, warm lamp light, navy night, gold accents. Look at a contact sheet of new art before rendering and fix anything that reads wrong. Commit new draw code and new PNGs to `kit/` so later runs reuse them.

## 5. Build

Make `/home/claude/eps/eN/` with `config.py` and `job.json` (same lines as job_N.json but keys without the `eN_` prefix). Use `kit/eps/example_e9/config.py` as the model; the config must define `N`, `TITLE`, `ORDER` (starting with `'H00'`), `HOOK_TEXT`, `NEXT_TEXT = 'BÖLÜM {N+1} İÇİN TAKİP ET'` (episode 48: `'SON'`), `LEAD = {'H00': 0.0}`, `TAIL` (last line 1.2), `FAST_FROM`, `RAIN_BASE`, `RAIN`, `CAP_LOW`, `GOLD`, `SFX` (first entry `('boom', 'H00', 0.0)`), and `shots(lin, punch)` with one shot per line in ORDER (H00 shot: the most striking picture, a `punch` zoom and `{'shake': [0.0]}`, no flash).
Then: `cd /home/claude/eps && python3 build_ep.py N` → `/home/claude/out/Sonsuz Hikaye - Bolum N - <title>.mp4`.
Check: `python3 compose_ep.py /home/claude/eps/eN stills 0.0 1.0 <a few more>` and look at them (captions must not cover faces; the first frame must already show picture + hook text); transcribe the final audio with faster-whisper (tr) and confirm every line is understood; duration 22–30 s.

## 6. Upload and schedule (no questions to Rauf)

For each finished episode N:
1. `cp` the mp4 to `$REPO/videos/epN.mp4`, commit, `git -c push.negotiate=true push`.
2. Wait ~60 s, then call Windsor.ai **youtube_upload_video**: `account "212197"`, `video_url https://raw.githubusercontent.com/mehdiyevr18/yt-video-for-rauf/main/videos/epN.mp4`, `made_for_kids false`, `privacy_status "private"`, `publish_at <slot>`, `category_id "1"`, title, description, tags (below). If it fails, retry once after 2 minutes.
3. Title: hook-first Turkish, ≤ 60 chars, a name or number where honest, ends `| Bölüm N`; lint with `python3 $REPO/kit/skills/title.py titles.txt` and pick the best of ~5.
   Description: `<hook sentence>...` blank line `Kayıp Haritanın Sırrı — Bölüm N` / `Hikâyenin başı: Bölüm 1 kanalda 👆 Bölüm N+1 için takip et!` blank line `#shorts #gizem #hikaye #animasyon #kayıpharitanınsırrı`. Tags: `gizem, hikaye, animasyon, kayıp haritanın sırrı, sonsuz hikaye, gizemli hikaye, türkçe hikaye, shorts`.
4. If a playlist titled "Kayıp Haritanın Sırrı" exists (Windsor get_data youtube fields `playlist_id`, `playlist_title`), add the video with **youtube_add_video_to_playlist**.
5. `git rm videos/epN.mp4`, commit, push (the repo is public; never leave videos in it).
6. Update `progress.json`: `last_episode`, append `{n, title, summary, ending}` to `episodes`, append `{n, video_id, publish_at}` to `scheduled`, advance `next_slot`. Commit and push after **each** episode, so a cut-off run loses nothing.

## 7. Analytics check (each run, a few minutes)

Read the channel's last-7-day per-video `views`, `average_view_duration`, `average_view_percentage` with Windsor get_data (connector youtube). Note in `progress.json` → `notes` one line if a pattern appears (e.g. which hooks keep viewers best), and use it when writing the next hooks. Do not message Rauf about it.

## 8. Messages to Rauf (Azerbaijani, via SendUserMessage)

- **Failure** that blocks the run (download refused, Windsor/YouTube error twice, GitHub push refused, schedule about to run dry within 24 h): one short message with what failed and what he must do. Do not advance `progress.json` for an episode that was not uploaded.
- **Series finished** (all 48 uploaded and scheduled): "🎉 Kayıp Haritanın Sırrı tamamlandı: 48 bölümün hamısı yükləndi və planlaşdırıldı. Son bölüm <date, time> paylaşılacaq." Add one line suggesting the next series. Send it only once (`series_finished_notified`).
- Otherwise send nothing.
