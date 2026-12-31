# somnayak.com

![Som and Jimmy, a fluffy white dog, nose to nose on the rocks](public/share.jpg)

My personal website: who I am, what I do, and a very fluffy dog. See it at [somnayak.com](https://somnayak.com).

## How it is made

One page, built with [Astro](https://astro.build), with plain CSS and one small script. No theme, no cookies and no trackers. The fonts come from the site itself. Animations calm down for anyone who asked their device for less motion.

| Part | Where |
|---|---|
| The page and its words | `src/pages/index.astro` |
| Jobs, projects, games and links | `src/data/site.ts` |
| The look | `src/styles/site.css` |
| The logo on the page | `src/components/Logo.astro` |
| The book I am reading | `src/data/reading.json`, picked from my [Hardcover](https://hardcover.app) shelf by `tools/currently-reading.mjs` |
| Security rules | `public/_headers` |

Cloudflare hosts it.

## The logo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="design/logo/out/som-nayak-on-dark-animated.svg">
  <img src="design/logo/out/som-nayak-on-light-animated.svg" alt="Som Nayak" width="420">
</picture>

Every letter is the same rounded tile with a few cuts in it. The N is the S, flipped. One Python script draws all of it. The files and the story are in [`design/logo`](design/logo).

## Looking after it

| I want to | Do this |
|---|---|
| See it on this computer | `npm install` once, then `npm run dev` |
| Change the book | `npm run book`, paste the Hardcover key, pick a number. The key is never saved |
| Update the résumé | Replace `public/som-nayak-resume.pdf` with a file of the same name |
| Change the logo | See [`design/logo`](design/logo) |
| Keep a name off the site | Add it to `private-words.txt`. That file is never uploaded |
| Build the finished files | `npm run build` (they land in `dist/`) |

A link set to `null` in `site.ts` is left off the page.

Before each build, `tools/check.mjs` stops everything if a photo still holds hidden data (place, time, camera) or if a page holds an email address or a phone number. It cannot read the résumé, so check that one by eye.

## Before this one

My older websites are on GitHub too: [2012](https://github.com/nayaksom/website_v1), [2016](https://github.com/nayaksom/website_v3), [2017](https://github.com/nayaksom/website_v4) and [2019](https://github.com/nayaksom/website_v5).

## Photos

The photos, the résumé and the logos are mine. Please enjoy them here and don't reuse them.
