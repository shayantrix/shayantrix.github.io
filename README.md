# My website (Jekyll on GitHub Pages)

## Publish once
1. Back up the old site: `git clone https://github.com/shayantrix/shayantrix.github.io`, then `git branch old-site && git push origin old-site`.
2. On `main`, delete the old files (`git rm -r .`), copy everything from this folder in (including `resume.pdf`), commit and push.
3. GitHub: Settings > Pages > Deploy from a branch > `main` / root.
4. Wait a minute or two. If it does not update, check the Actions tab for the build error.

## Add a post
    python3 new_post.py "My new topic"
Edit the created file in `_posts/`, put images in the matching `assets/img/` folder,
uncomment `figures:` to get small previews, then commit and push.

Without a computer: on github.com, create `_posts/YYYY-MM-DD-title.md` and paste `post-template.md`.

## Things that catch people out
- The file name must start with the date (`YYYY-MM-DD-`).
- Posts dated in the future are not shown.
- If code contains `{{` or `{%`, wrap that block in `{% raw %}` and `{% endraw %}`.

## Preview locally (optional)
    gem install jekyll jekyll-feed kramdown-parser-gfm webrick
    jekyll serve
