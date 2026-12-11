# Cloud Access & Credentials Setup
**Status:** In Progress
**Purpose:** Give all 4 cloud sessions complete access to GitHub, Buffer, YouTube, vidIQ without asking user

---

## What Each Cloud Needs

### Cloud 1: Monitor & Queue Manager
✓ GitHub (read access to shorts-studio repo)
✓ Buffer OAuth connection (create/edit posts, list channels, track metrics)
✓ YouTube API (videos.update, playlist operations, channel stats)
✓ vidIQ (optional: for future thumbnail/title scoring if credits available)

### Cloud 2: Robbie Builder
✓ GitHub (read access to shorts-studio repo for render scripts)
✓ YouTube API (video.upload for uploading rendered chapters)

### Cloud 3: Return Cycle Builder
✓ GitHub (read access to shorts-studio repo for render scripts)
✓ YouTube API (video.upload for uploading rendered shorts)

### Cloud 4: Algorithm Optimization Engine
✓ GitHub (read access to shorts-studio repo)
✓ YouTube API (videos.list, videos.update, channel analytics)
✓ vidIQ (keyword_research, score_title, score_thumbnail, generate_thumbnail)

---

## Setup Checklist

### 1. GitHub Setup
- [ ] shorts-studio repository URL: `https://github.com/[USERNAME]/shorts-studio`
- [ ] Repository is PUBLIC (or cloud sessions have read access)
- [ ] Git credentials stored in environment (SSH key or personal access token)
- [ ] All clouds can clone: `git clone https://github.com/[USERNAME]/shorts-studio`

### 2. Buffer Setup
- [ ] Buffer OAuth connected to user's Buffer account
- [ ] Organization ID stored in env variable: `BUFFER_ORG_ID`
- [ ] All clouds can call: `list_channels`, `list_posts`, `create_post`, `get_aggregated_post_metrics`
- [ ] Monitor session has permission to auto-fill Buffer queue

### 3. YouTube API Setup
- [ ] YouTube API credentials (OAuth token or API key) stored securely
- [ ] Credentials stored in env variable: `YOUTUBE_API_KEY` or `YOUTUBE_OAUTH_TOKEN`
- [ ] All clouds can call:
  - `videos.list` (get channel videos)
  - `videos.update` (update title, description, tags)
  - `playlistItems.insert` (add videos to playlists)
  - `videos.insert` (upload new videos - Robbie/RC builders only)
- [ ] Quota: Monitor API usage, alert if approaching limits
- [ ] Default playlists created:
  - "History Shorts" - for History series
  - "Robbie and the Glowing Tree" - for Robbie chapters
  - "Return Cycle" - for RC shorts

### 4. vidIQ Setup (Optional but Recommended)
- [ ] vidIQ API key stored in env variable: `VIDIQ_API_KEY`
- [ ] Algorithm Optimizer can call:
  - `keyword_research` (trending keywords)
  - `score_title` (title scoring)
  - `score_thumbnail` (thumbnail scoring)
  - `generate_thumbnail` (AI thumbnail generation - if credits available)
- [ ] vidIQ credits balance tracked (3 remaining, reset Jan 9, 2027)

---

## Environment Variables (All Clouds)

Each cloud session needs access to these env vars:

```bash
# GitHub
export GITHUB_TOKEN="ghp_xxxxxxxxxxxx"  # Personal access token (read repo)

# Buffer
export BUFFER_ORG_ID="org_xxxxxxxx"      # Buffer organization ID
export BUFFER_API_KEY="xxxxxxxxxxxx"    # Buffer API key (if using API key instead of OAuth)

# YouTube
export YOUTUBE_API_KEY="AIzaSyxxxxxx"    # YouTube API key (read-only ops)
export YOUTUBE_OAUTH_TOKEN="ya29.xxx"   # YouTube OAuth token (write ops)
export YOUTUBE_CHANNEL_ID="UCxxxxxx"    # Your channel ID

# vidIQ
export VIDIQ_API_KEY="xxxxxxxxxxxxx"    # vidIQ API key

# General
export SHORTS_STUDIO_PATH="/home/user/shorts-studio"
export MASTER_SCHEDULE_PATH="/home/user/shorts-studio/MASTER_SCHEDULE.json"
export STATE_JSON_PATH="/home/user/shorts-studio/state.json"
```

---

## Per-Cloud Credentials

### Cloud 1: Monitor & Queue Manager
```bash
Needs:
- GITHUB_TOKEN (read shorts-studio)
- BUFFER_ORG_ID + BUFFER_API_KEY
- YOUTUBE_API_KEY (read ops)
- YOUTUBE_OAUTH_TOKEN (write ops for videos.update, playlists)
- YOUTUBE_CHANNEL_ID

Tasks requiring credentials:
- topup.py (Buffer API calls)
- videos.update (YouTube API)
- community.py (YouTube comments)
```

### Cloud 2: Robbie Builder
```bash
Needs:
- GITHUB_TOKEN (read shorts-studio for render scripts)
- YOUTUBE_OAUTH_TOKEN (for videos.insert - uploading chapters)
- YOUTUBE_CHANNEL_ID

Tasks requiring credentials:
- Rendering uses local scripts (no creds needed)
- Uploading final.mp4 to YouTube (optional - Monitor handles this)
```

### Cloud 3: Return Cycle Builder
```bash
Needs:
- GITHUB_TOKEN (read shorts-studio for render scripts)
- YOUTUBE_OAUTH_TOKEN (for videos.insert - uploading shorts)
- YOUTUBE_CHANNEL_ID

Tasks requiring credentials:
- Rendering uses local scripts (no creds needed)
- Uploading final.mp4 to YouTube (optional - Monitor handles this)
```

### Cloud 4: Algorithm Optimization Engine
```bash
Needs:
- GITHUB_TOKEN (read shorts-studio)
- YOUTUBE_API_KEY (read ops)
- YOUTUBE_OAUTH_TOKEN (write ops for videos.update)
- YOUTUBE_CHANNEL_ID
- VIDIQ_API_KEY (keyword research, scoring, thumbnails)

Tasks requiring credentials:
- vidIQ keyword_research
- YouTube videos.list (get channel videos)
- YouTube videos.update (rewrite titles, tags, descriptions)
```

---

## How to Provide Credentials to Clouds

Option 1: Environment Variables (Recommended)
- Each cloud session gets a `.env` file or environment variables set at startup
- Variables loaded automatically, no hardcoding needed

Option 2: Credentials File
- Create `/home/user/shorts-studio/.credentials.json` (gitignored)
- Clouds read on startup
- Example:
  ```json
  {
    "github_token": "ghp_xxx",
    "buffer_org_id": "org_xxx",
    "youtube_channel_id": "UC_xxx",
    "youtube_oauth_token": "ya29_xxx",
    "vidiq_api_key": "xxx"
  }
  ```

Option 3: Request Credential Tool (Best for Sensitive Data)
- Clouds call `request_credential` for each API
- User approves once, credentials stored on environment
- Clouds never see the value, only get access

---

## Testing Credentials (After Setup)

Each cloud should verify access on startup:

**Monitor:**
```bash
# Test GitHub
git clone https://github.com/[USERNAME]/shorts-studio /tmp/test

# Test Buffer
python3 -c "from topup import list_buffer_channels(); print(list_buffer_channels())"

# Test YouTube
python3 -c "from youtube import get_channel_stats(); print(get_channel_stats())"
```

**Robbie/RC Builders:**
```bash
# Test GitHub
git clone https://github.com/[USERNAME]/shorts-studio /tmp/test
```

**Algorithm Optimizer:**
```bash
# Test YouTube API
python3 -c "from youtube import list_channel_videos(); print(list_channel_videos())"

# Test vidIQ
python3 -c "from vidiq import keyword_research('mystery'); print(...)"
```

---

## Failure Recovery

If credentials expire/fail:
- Cloud logs error: "Authentication failed: YouTube API"
- Cloud retries once after 1 minute
- Cloud reports to Monitor/Master: "Credential needs refresh"
- Master updates credentials and signals cloud to reload

If cloud can't access credentials file:
- Cloud falls back to `request_credential` tool
- Prompts user for permission
- Continues after user approves

---

## Security Notes

✓ Never commit `.credentials.json` or `.env` to GitHub
✓ Use environment variables for sensitive data (not config files)
✓ Request credentials via MCP `request_credential` tool (best practice)
✓ Rotate tokens/keys every 90 days
✓ Use least-privilege API keys (read-only where possible)
✓ GitHub: Use personal access token with minimal scopes (repo:read)
✓ YouTube: Use OAuth, not API keys (better scoping)
✓ Buffer: Use OAuth connection (automated, no token storage needed)

---

**Setup Status:** Waiting for user to provide:
1. GitHub repository URL (or username for auto-creation)
2. Confirmation to proceed with credential setup
