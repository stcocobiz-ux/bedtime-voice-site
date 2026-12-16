# Website redesign review evidence

The screenshots and Lighthouse results below document the December 2 redesign. For version 1.1, see [image provenance](asset-provenance.json) and [current static checks](static-checks.json).

## Scope

English and Simplified Chinese landing pages, bilingual support, unchanged legal body text with matching site navigation/style. Existing GitHub Pages publication remains root of `main` with `build_type=legacy`. The baseline has no duplicate front matter.

## Screenshots

| Language | Mobile, 390 × 844 viewport                                       | Desktop, 1440 × 1000 viewport                                             |
| -------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------- |
| English  | [First screen](en-first-screen.png) · [Full page](en-mobile.jpg) | [First screen](en-desktop-first-screen.png) · [Full page](en-desktop.jpg) |
| 简体中文 | [首屏](zh-first-screen.png) · [完整页面](zh-mobile.jpg)          | [首屏](zh-desktop-first-screen.png) · [完整页面](zh-desktop.jpg)          |

Full-page screenshots are browser captures from Lighthouse; first-screen PNGs are the unaltered top 844 / 1000 pixels of those captures. JPEG compression comes from Lighthouse itself.

## Checks completed

- `python3 docs/review/verify_static_site.py`: pass. [Machine-readable results](static-checks.json).
- Legal body text: HTML tags removed and whitespace normalised, from document H1 through Contact, excluding navigation/footer. [Privacy before](privacy-body-before.txt), [after](privacy-body-after.txt), [empty diff](privacy-body.diff); [Terms before](terms-body-before.txt), [after](terms-body-after.txt), [empty diff](terms-body.diff). SHA-256 values match in `static-checks.json`.
- Eight English FAQ answers preserved; all eight translated. [New Chinese translations, for R review](support-translations.md).
- Mobile Lighthouse 13.6.0, simulated Slow 4G, 390 × 844: **English 100 / 100 / 100, Chinese 100 / 100 / 100** for performance / accessibility / SEO. [English score screenshot](lighthouse-en-mobile.png), [Chinese score screenshot](lighthouse-zh-mobile.png), [metrics and captured network URLs](lighthouse-summary.json). These are local lab scores, not a guarantee of live GitHub Pages performance.
- Captured Chromium DevTools network records for both homepages: no external page-load requests. Static checks also reject external resource URLs, scripts, iframes, CSS imports, and remote fonts across all five product pages. User-initiated navigation to App Store or email is intentional.
- Language switching tested in the browser. FAQ opened/closed with Return and its answer appeared in the accessibility tree. Skip link, visible focus, native details/summary, and reduced-motion CSS are present.
- English and Chinese download buttons actually clicked through to `apps.apple.com/us/app/bedtime-voice-parent-stories/id6794554194`, showing Bedtime Voice: Parent Stories, Haiyun Peng, and version 1.0.1. [Destination screenshot](app-store-destination.png). The App Store may redirect to the visitor's local storefront and remove parameters from the displayed destination URL.
- OG tags include title, description, canonical URL, local 1200 × 630 PNG, dimensions, and image alt. The WhatsApp / WeChat applications themselves were not exercised; this meets the requirement's explicit metadata-verification alternative.
- Smart App Banner meta is present on all five pages with `ct=web_banner`. An actual iPhone Safari banner was not device-tested.
- No concrete prices, testimonials, sleep/medical outcomes, unsupported features, analytics, cookies, third-party runtime assets, or new purchasing promises were added. Human copy review uses the supplied December 2 brief.

## Deliberate details for review

- Support is one bilingual page; its language sections use `lang` and fragment links. The two homepages have reciprocal `hreflang` plus x-default. Legal documents remain English-only, so they advertise only English / x-default instead of inventing a Chinese legal translation.
- The step-two screenshot shows the real Home screen's **Voice preview entry**, not an invented preview-player screen. Chinese step-three uses the original Chinese UI Library capture, which also contains an English pack; the Chinese hero uses the published Chinese-store Library artwork.
- The provided privacy policy baseline already describes first-party product analytics. That body is preserved exactly; no website analytics were added.
- Official Apple badges downloaded unchanged from `developer.apple.com/assets/elements/badges/download-on-the-app-store.svg` and `download-on-the-app-store-cn.svg`; used at 48px height with surrounding space. See [Apple badge guidelines](https://developer.apple.com/app-store/marketing/guidelines/).
- Campaign reporting is aggregate and thresholded, not a promise to identify every downloader: [Apple campaign rules](https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links). Banner visibility depends on Safari support and device state: [Apple Smart App Banner documentation](https://developer.apple.com/documentation/webkit/promoting-apps-with-smart-app-banners).

Raw Lighthouse JSON, HTML, and DevTools logs are also retained locally next to this checkout in `site-redesign-evidence-2026-12-02/`; production pages need no diagnostic dependencies.
