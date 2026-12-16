# Bedtime Voice public site

Bilingual, mobile-first product pages for Bedtime Voice: Parent Stories. Plain HTML and CSS; no runtime JavaScript, build step, external fonts, analytics, or cookies.

## Existing publication

GitHub Pages publishes the root of `main` using the existing legacy Pages pipeline. Merge reviewed pull requests to publish; do not push redesign work directly to `main`. No Pages settings, custom domain, Jekyll configuration, or deployment workflow were changed. The checked baseline had no front matter or Jekyll configuration to remove.

- English: https://stcocobiz-ux.github.io/bedtime-voice-site/
- 简体中文: https://stcocobiz-ux.github.io/bedtime-voice-site/zh/
- Support (English and 简体中文): https://stcocobiz-ux.github.io/bedtime-voice-site/support.html
- Privacy: https://stcocobiz-ux.github.io/bedtime-voice-site/privacy.html
- Terms: https://stcocobiz-ux.github.io/bedtime-voice-site/terms.html

## Preview and verify

```sh
python3 -m http.server 8765 --bind 127.0.0.1
python3 docs/review/verify_static_site.py
```

Review evidence is in [docs/review](docs/review/README.md). The static verifier compares legal body text to baseline `d2b094ce7df8f2eb196d3bccdd7d7daedd832b1a`, checks all page links and resources, attribution tokens, banners, and the eight original support answers and the bilingual 1.1 recording instructions. It does not replace editorial, device, or legal review.

## Content and privacy boundaries

- The original Privacy Policy and Terms body text is preserved; only page styling, metadata, and navigation changed. English-only legal pages identify English as their language; their Chinese navigation points to the Chinese homepage rather than implying a translated legal document.
- The new Chinese homepage and support translations require R's editorial review. See [the original eight support translations](docs/review/support-translations.md).
- App Store download links use provider token `129105824` and campaign tokens `web_site` (English) / `web_site_zh` (Chinese). Smart App Banners use `web_banner`.
- Apple's campaign reports have privacy thresholds and attribution rules; these URLs do not guarantee a separately visible record of every download. Smart App Banners are a Safari feature and may not appear in in-app browsers.
- All artwork, badges, icons, and screenshot variants are local. The recording screens come from the 1.1 store kit. The hero, preview and library images come from the 1.0.1 campaign. See [asset provenance](docs/review/asset-provenance.json).
- The original screenshots are preserved in the local ASO material pack. Web variants use proportional resizing and WebP compression only. Do not invent app screens, testimonials, prices, or product features.

Operator: Haiyun Peng · support.bedtimevoice@gmail.com
