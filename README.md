# Where Next

A small phone app for day outings. Save places you want to try, then press **Decide for me**
when you don't know where to go. It suggests three places from your own list, putting the ones
you saved long ago and forgot about first.

It is one HTML file with no backend, no login and no build step. Your places are stored in the
browser on your phone.

## How suggestions are picked

| Place | Treatment |
|---|---|
| Never visited | Suggested first; the longer ago you saved it, the more often it comes up |
| Rated 4–5★, last visit 2+ months ago | Comes back as a favourite |
| Visited in the last 2 weeks | Skipped |
| Rated 1–2★ | Never suggested |
| Anything else | Suggested now and then |

Picks are random within those rules, so **Shuffle** gives a new set. You can filter by type
(Eat, Café, Do, Shop) and by area.

## Run it on your computer

```bash
cd ~/where-next
python3 -m http.server 8765
```

Open http://localhost:8765. Your phone can't reach this address, so test on the phone after
you deploy.

## Put it online with GitHub Pages

1. Create an empty repository on GitHub, for example `where-next`. It can be public or, on a
   paid plan, private.
2. Push this folder:
   ```bash
   cd ~/where-next
   git remote add origin git@github.com:<your-user>/where-next.git
   git push -u origin main
   ```
3. On GitHub, open **Settings → Pages**. Under **Build and deployment**, choose
   **Deploy from a branch**, branch `main`, folder `/ (root)`, then **Save**.
4. After about a minute the app is live at `https://<your-user>.github.io/where-next/`.

All paths in the app are relative, so it works under the `/where-next/` sub-path.

## Install it on your phone

- **iPhone (Safari):** open the URL, tap **Share → Add to Home Screen**.
- **Android (Chrome):** open the URL, tap **⋮ → Add to Home screen** (or **Install app**).

Install it rather than using it in a browser tab. On iPhone, Safari can clear a website's
stored data after 7 days without a visit; an app on the home screen is not cleared that way.

On Android, the installed app also shows up in the **Share** menu. Share a place from Google
Maps, TikTok or Instagram to **Where Next** and the add form opens with the link filled in.
iPhone doesn't support this, so copy the link and paste it into the form instead.

## Back up your places

Your places live only on your phone. Use **More → Export backup** every few weeks and save the
file to Drive, iCloud or email. **Import backup** merges a file back in: places with the same
ID are replaced, new ones are added, nothing is duplicated. The More tab reminds you when your
last export is over 30 days old.

## Changing the app

- Everything is in `index.html` (layout, styles and code).
- After any change, bump `CACHE` in `sw.js` (for example `where-next-v2`) before you push.
  Phones keep the old files until that name changes.
- Icons are drawn by `tools/make_icons.py` (standard library only):
  `python3 tools/make_icons.py` from the project root.

## Files

| File | Purpose |
|---|---|
| `index.html` | The whole app |
| `manifest.webmanifest` | Name, icons and share target for installing on a phone |
| `sw.js` | Service worker: caches the app so it opens offline |
| `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` | Home screen icons |
| `tools/make_icons.py` | Regenerates the icons |
