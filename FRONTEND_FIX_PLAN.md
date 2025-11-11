# Frontend Fix Plan

## Current Issues

1. **Navigation broken**: Links go to `/guide`, `/chatbot` but pages are in `/pages/guide.html`
2. **API calls broken**: Forms POST to old endpoints like `/predict/` instead of `/api/v1/diagnose`
3. **HTMX rendering**: Pages expect HTML responses but new backend returns JSON
4. **Form data format**: Old endpoints use Form, new endpoints use JSON

## Two Solutions

### Solution 1: Update Frontend to Use New API (Recommended)
Convert all pages to call new REST API endpoints with JavaScript

### Solution 2: Keep Old Backend Running
Run old monolithic backend alongside new backend

## Recommendation: Solution 1

Update frontend to properly integrate with new backend API.

---

## Changes Needed

### 1. Nginx Configuration ✅ (Already Fixed)
- Added URL rewriting for clean URLs
- Added API proxy to backend
- Routes `/guide` → `/pages/guide.html`

### 2. Index Page (Main Upload)
**Current**: Uses HTMX POST to `/predict/`  
**Need**: Use Fetch API POST to `/api/v1/diagnose`

### 3. Chatbot Page
**Current**: Uses Fetch API to `/api/v1/chatbot` with Form data  
**Need**: Change to `/api/v1/chat` with JSON

### 4. Weather Page
**Current**: Uses Fetch API to `/api/v1/weather` with Form data  
**Need**: Change to `/api/v1/forecast` with JSON

### 5. Result Page
**Current**: Server-side rendered  
**Need**: Client-side rendering with API response

---

## Implementation Order

1. Fix nginx.conf ✅
2. Update chatbot.html to use new API
3. Update weather.html to use new API
4. Update index.html to use new API
5. Create result.html client-side version
6. Rebuild frontend container
7. Test all pages

