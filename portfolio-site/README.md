# Portfolio site (static, for GitHub Pages)

## Put it live
1. Make a GitHub account (turn on two-factor login in Settings, Password and authentication).
2. Create a new public repository named `YOURUSERNAME.github.io` (exactly that, with your real username). Do not add a README or licence in the form.
3. Upload this folder's contents (not the folder itself). Easiest way: in the new repository click "uploading an existing file", open this folder on your computer, select everything inside it (including the hidden `.nojekyll` file if your system shows it), drag it into the page, wait until every file is listed, and click Commit changes. The site has 88 files, under the 100-file limit of the browser upload. For later updates with many files, use GitHub Desktop (desktop.github.com) or Git: `git add .`, `git commit -m "Update"`, `git push`.
4. In the repository open Settings, Pages. Under Build and deployment choose Source: Deploy from a branch, Branch: main, Folder: /(root), then Save.
5. Wait one to two minutes. The site is at `https://YOURUSERNAME.github.io`. Tick Enforce HTTPS if it is offered.

## Edit later
- Change text: open `index.html` or `projects/<name>.html`, edit, then commit and push (GitHub Desktop: Commit, then Push origin). The change shows within about a minute.
- Add a photo: copy the file into `assets/images/<project>/`, then add a block like this inside the `<div class="grid">` of that project page:
  `<figure><a href="../assets/images/tower/new.png"><img src="../assets/images/tower/new.png" alt="Description" loading="lazy"></a><figcaption>Caption</figcaption></figure>`
- Replace a photo: save the new file with the same name in the same folder.
- Change the order: move the `<figure>` blocks up or down.
- Optional: all text lives in `tools/content.json`. After editing it, run `python tools/build.py` to rebuild every page.
- Style (colours, fonts, spacing): `assets/css/style.css`.

## Custom domain (optional, later)
Buy a domain, then in Settings, Pages, Custom domain enter it, and add the DNS records GitHub lists at your registrar.
