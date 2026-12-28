# Deployment and hosting

## What is deployed today

Nothing. This repository defines no cloud resources: no Dockerfile, no
Terraform, no `app.yaml`, no `cloudbuild.yaml`, no serverless config, no
database, no API keys, no runtime of any kind. It is a CAD model, eight STL
files, renders and documentation.

Current hosting cost: whatever GitHub charges to host a public repository,
which is nothing.

There is therefore nothing to migrate, nothing to scale to zero and no
container image to shrink. The rest of this page covers the two costs that
do exist, CI and a possible download page, and what the cheap options are if
someone wants one.

Sizes, measured on 2026-12-28: 64 tracked files, 10.8 MiB in the working
tree, 17.1 MiB packed.

## Continuous integration

`.github/workflows/ci.yml` runs `scripts/check.sh` on `ubuntu-latest`. GitHub
Actions is free for public repositories, so this costs nothing today. If the
repository ever goes private, the job becomes billable minutes.

Measured locally on 2026-12-28, Windows, OpenSCAD 2021.01: the full check
takes 87 seconds. Almost all of it is the eight CGAL part exports:
needle_disc 29 s, manifold 28 s, button 22 s, bellows 18 s, housing 6 s,
plunger 6 s, check_valve 2 s, skin_skirt 2 s. A GitHub runner is slower than
this machine, so budget two to four minutes per run. The workflow caps the
job at 30 minutes.

### Making CI cheaper and faster

Ranked by payoff. Each one names the measurement that would confirm it, and
none of them has been done.

1. **Export only the parts whose source changed.** The check re-exports all
   eight parts every run, but one part rarely changes. Gating on
   `git diff --name-only` against the base would skip most of the 113
   seconds. Confirm by timing a docs-only pull request before and after.
   This is the only change here likely to matter.
2. **Cache the apt download of OpenSCAD.** `apt-get install openscad` pulls
   roughly 40 MB of packages each run. Confirm by reading the "Install
   OpenSCAD" step duration in two consecutive runs. Expect single-digit
   seconds, so do this only after step 1.
3. **Lower `$fn` for the CI export.** `$fn = 64` drives the triangle counts
   and the CGAL cost. Do not do this: it would change the exported geometry
   and break the comparison against the committed STLs, which is the whole
   point of the check.

## If you want a public page for the design

The project has no server side: no accounts, no uploads, no database, no
dynamic content. It is a document and some files to download. That makes
every static host adequate and makes a compute platform the wrong shape.

### Option A, recommended: GitHub Pages

Free, already where the files are, no new account, no build step if you
serve the markdown through a Jekyll theme or publish a single HTML page.
The repository is 17.1 MiB packed, far inside any static host's limits.

Steps:

1. Settings, then Pages.
2. Source: Deploy from a branch. Branch `main`, folder `/` or `/docs`.
3. Save. The site appears at `https://<user>.github.io/hardware_projects/`.

Caveat: GitHub Pages limits were not read for this document, so confirm them
before publishing anything much larger than this repository.

### Option B: Cloudflare Pages

Also free and a better CDN. Limits from `pricing.md`: 500 builds per month,
20,000 files, 25 MiB per asset
(https://developers.cloudflare.com/pages/platform/limits/). This repository
has 64 files and its largest asset is `lifeline/uploads/preview.mp4` at
4.9 MiB, so it fits with room to spare.

Steps: connect the GitHub repository in the Cloudflare dashboard, set the
build command to none and the output directory to the folder you want
served.

### Option C: Vercel Hobby

Works, but it is the wrong tool and it carries a licensing question. From
`pricing.md`: Hobby gives 100 GB transfer per month and exceeding a limit
pauses the team for up to 30 days (https://vercel.com/docs/limits). Vercel's
terms have historically restricted Hobby to non-commercial use and that was
not confirmed on the pages read, so check the terms before any commercial
use. For a static page with no functions, this buys nothing over options A
and B.

### Options that do not fit

- **Hugging Face Spaces.** A static Space is free, but a Gradio or Docker
  Space needs a PRO or Team plan
  (https://huggingface.co/docs/hub/spaces-overview). There is nothing here
  to run, so only the static tier would apply, and it is worse than A or B.
- **Render.** The free web service sleeps after 15 minutes idle and takes
  about a minute to wake (https://render.com/docs/free). Paying a cold start
  to serve a static file is the wrong trade.
- **Supabase.** Free projects pause after a week of inactivity
  (https://supabase.com/pricing). There is no data to store.

## If it must run on Google Cloud

Billing is currently disabled on the operator's Google Cloud projects, so
nothing here is live and none of the following is being spent.

Serving a static page from Cloud Run is more expensive and more work than
any option above, but if an existing Google Cloud setup has to absorb it,
these are the settings that keep the bill near zero. All figures are
arithmetic on the list prices in `pricing.md`
(https://cloud.google.com/run/pricing), not a bill.

- **`--min-instances=0`.** An idle minimum instance is billed. Estimate: one
  idle 1 vCPU / 512 MiB instance is about $10 per month, and 2 vCPU / 2 GiB
  about $26, before the free tier. For a page nobody loads at 3am this is
  the entire bill, and setting it to zero removes it.
- **`--max-instances`**, set to something small such as 5. A static page
  cannot usefully scale further, and the cap turns a traffic spike or a
  crawler loop into slow responses instead of a surprise invoice.
- **Request-based billing.** The free tier is 180,000 vCPU-seconds, 360,000
  GiB-seconds and 2,000,000 requests per month at us-central1 rates. A
  documentation page would not come close.
- **`--memory=512Mi --cpu=1`.** Nothing here needs more.
- **An Artifact Registry cleanup policy.** The always-free tier is 0.5 GB
  (https://docs.cloud.google.com/free/docs/free-cloud-features). A few
  untagged images will pass that, and then it is billed. Keep the last three
  versions and delete untagged images older than a week.
- **A slim image.** If a container is ever written here, start from a static
  file server on a distroless or Alpine base and add a `.dockerignore` that
  excludes `lifeline/src/stl/`, `lifeline/src/renders/`, `.git/` and
  `lifeline/uploads/`, which together are most of the 10.8 MiB. None of it
  belongs inside an image that serves HTML.

No such config exists in the repository and none was added, because adding a
Dockerfile for a service nobody runs would be dead weight.

## Checked on

Hosting limits were read on 2026-12-28 from the pages cited above. They
change. Recheck before acting on any number here.
