# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased] - 2026-12-20

### Added
- Added `-limit` / `--limit` CLI argument in `main.py` (with positive integer validation) to cap the maximum number of videos fetched and embedded when running with `--refetch`.
- Added `limit` parameter to `get_videos()` in `youtube_utils/get_video_ids.py` to pass `max_results=limit` when fetching channel videos.
- Added `_normalize_channel_target()` helper in `youtube_utils/get_video_ids.py` so bare channel usernames (without `@`) are normalized to `@handle` while preserving `@handle`, `UC...` channel IDs, and full URLs.

### Changed
- Replaced `scrapetube` with `ytscrape` (`https://github.com/vsmutok/ytscrape.git`) in `youtube_utils/get_video_ids.py` (`YouTube().channel_videos`) to fix channel video scraping against YouTube's updated `lockupViewModel` page structure.
- Guarded `all_videos` in `main.py` against `None` when no videos are found and sliced `all_videos[:args.limit]` before thumbnail embedding.
- Updated `README.md` to document `-limit` / `--limit`, `--refetch`, and supported `-youtuber` channel formats.
