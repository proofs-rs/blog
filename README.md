# proofs.rs blog

Markdown source for [proofs.rs/blog/](https://proofs.rs/blog/), built with Hugo and the [PaperMod](https://github.com/adityatelange/hugo-PaperMod) theme. The proofs.rs Worker serves the published GitHub Pages build at the same article and feed URLs.

## Write and preview

1. Add a Markdown file under `content/` with TOML front matter (`title`, `date`, `slug`, and `author`). Leave the optional `description` absent if the post does not need one. Keep a published slug and RSS GUID stable. Imported articles also retain their original URL.
2. Install **Hugo extended v0.152.2** and Git. Run `sh scripts/build.sh`. It checks out the pinned PaperMod v8.0 commit on the first build and creates `public/`. To use a specific Hugo binary, set `HUGO=/path/to/hugo`.
3. Preview with `hugo server` after the first build. Static output is mounted under `/blog/`, with the feed at `/blog/rss.xml`.
4. Commit the source, not the generated directory. Every push to main builds and checks the articles and RSS feed, then deploys the generated site to GitHub Pages. The deployed commit is available at [revision.txt](https://proofs.rs/blog/revision.txt). Check the Publish blog workflow for build or deployment failures. To roll back, revert the change on main.

The site's templates omit inline scripts and styles to match the production content security policy. The introductory lean-miri post's formulas are rendered as MathML at build time. No external image or math-rendering scripts are needed. PaperMod is distributed under the MIT license, included at `static/licenses/papermod.txt`.

## Migration from Hashnode

The [old public RSS feed](https://proofs-rs.hashnode.dev/rss.xml) contained three articles. Their titles, bylines, dates, slugs, body content, and feed GUIDs were retained. The new site provides its own page metadata and keeps the old publication accessible; old subscriptions, comments, and private drafts are not migrated automatically.
