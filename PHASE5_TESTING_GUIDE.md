# Phase 5 Testing Guide - Chat History Frontend

## Quick Start Testing

### Prerequisites
- Docker containers running (backend on :8000, frontend on :3000)
- Test user account: user@test.com / pass123

---

## Test Scenarios

### 1. Guest User Experience

**Steps:**
1. Open browser to http://localhost:3000/chatbot
2. Verify NO sidebar is visible
3. Type a message: "Cách trồng lúa?"
4. Click send
5. Verify AI response appears
6. Refresh page
7. Verify messages are GONE (not saved)

**Expected Results:**
- ✅ Chatbot works without login
- ✅ No sidebar shown
- ✅ Messages not persisted
- ✅ Login/Register buttons visible in nav

---

### 2. First Login & Chat

**Steps:**
1. Click "Đăng nhập" in top-right navigation
2. Login with: user@test.com / pass123
3. Verify redirect to home page
4. Navigate to /chatbot
5. Verify sidebar appears with "Chưa có cuộc trò chuyện nào"
6. Type message: "Triệu chứng bệnh đạo ôn lúa?"
7. Send message
8. Wait for AI response
9. Verify conversation appears in sidebar
10. Refresh page
11. Verify messages still there

**Expected Results:**
- ✅ Sidebar shows after login
- ✅ Empty state displayed initially
- ✅ First message creates conversation
- ✅ Conversation appears in sidebar with title
- ✅ Messages persist after refresh
- ✅ User menu shows in navigation

---

### 3. Multiple Conversations

**Steps:**
1. While logged in at /chatbot
2. Click "➕ Cuộc trò chuyện mới"
3. Verify chat area clears
4. Send new message: "Cách bón phân cho lúa?"
5. Wait for response
6. Verify 2 conversations in sidebar
7. Click on first conversation
8. Verify old messages load
9. Click on second conversation
10. Verify new messages load

**Expected Results:**
- ✅ New conversation button works
- ✅ Chat area resets
- ✅ Multiple conversations tracked
- ✅ Can switch between conversations
- ✅ Correct messages load for each
- ✅ Active conversation highlighted

---

### 4. Delete Conversation

**Steps:**
1. Hover over a conversation in sidebar
2. Verify red delete button appears
3. Click delete button
4. Verify confirmation dialog appears
5. Click OK to confirm
6. Verify conversation removed from sidebar
7. If it was active conversation, verify UI switches to new conversation

**Expected Results:**
- ✅ Delete button shows on hover
- ✅ Confirmation required
- ✅ Conversation deleted from list
- ✅ If active, switches to new conversation
- ✅ Messages no longer accessible

---

### 5. Sidebar Behavior

**Steps:**
1. Logged in with multiple conversations
2. Verify sidebar visible on desktop
3. Resize browser to mobile width (<768px)
4. Verify sidebar still works
5. Click X to close sidebar (mobile)
6. Verify floating chat button appears
7. Click floating button
8. Verify sidebar reopens

**Expected Results:**
- ✅ Sidebar responsive
- ✅ Can close on mobile
- ✅ Toggle button appears when closed
- ✅ Can reopen sidebar
- ✅ Smooth animations

---

### 6. Navigation User Menu

**Steps:**
1. Logged in
2. Click on user avatar/name in navigation
3. Verify dropdown menu appears with:
   - User name
   - Email
   - "Tài khoản" link
   - "Đăng xuất" button
4. Click outside dropdown
5. Verify dropdown closes
6. Click avatar again
7. Click "Đăng xuất"
8. Verify redirect to home
9. Verify sidebar hidden

**Expected Results:**
- ✅ Dropdown opens/closes correctly
- ✅ User info displayed
- ✅ Logout works
- ✅ Redirects after logout
- ✅ Sidebar hidden after logout

---

### 7. Conversation Metadata

**Steps:**
1. Logged in with existing conversations
2. Look at conversation list
3. Verify each shows:
   - Title (from first message)
   - Message count
   - Last updated time (e.g., "5 phút trước")
4. Send a new message in active conversation
5. Verify message count updates
6. Verify timestamp updates

**Expected Results:**
- ✅ Titles auto-generated
- ✅ Message counts accurate
- ✅ Timestamps formatted in Vietnamese
- ✅ Relative time display (minutes/hours/days)
- ✅ Updates after new messages

---

### 8. Long Conversation Handling

**Steps:**
1. Create conversation with 10+ messages
2. Verify sidebar shows correct count
3. Click to load conversation
4. Verify all messages load
5. Verify scroll works in chat area
6. Verify auto-scroll to bottom on new message

**Expected Results:**
- ✅ All messages load correctly
- ✅ Scrolling works
- ✅ Performance acceptable
- ✅ Auto-scroll works

---

### 9. Error Handling

**Steps:**
1. Open browser DevTools Console
2. Stop backend container: `docker stop nongtri_backend`
3. Try to send message
4. Verify error message appears
5. Verify error logged to console
6. Restart backend: `docker start nongtri_backend`
7. Try again, verify works

**Expected Results:**
- ✅ Graceful error handling
- ✅ User-friendly error message
- ✅ No app crash
- ✅ Recovers when backend returns

---

### 10. Cross-Browser Testing

**Test in each browser:**
- Chrome/Edge
- Firefox
- Safari
- Mobile browsers

**Verify:**
- ✅ Layout correct
- ✅ Animations smooth
- ✅ Buttons clickable
- ✅ Text readable
- ✅ No console errors

---

## API Endpoint Testing

### Test with cURL

**1. Create Conversation:**
```bash
# Get token first
TOKEN=$(curl -s -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@test.com","password":"pass123"}' | jq -r '.access_token')

# Create conversation
curl -X POST http://localhost:8000/api/v1/conversations \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Conversation","description":"Testing"}'
```

**2. List Conversations:**
```bash
curl -X GET http://localhost:8000/api/v1/conversations \
  -H "Authorization: Bearer $TOKEN"
```

**3. Get Conversation Detail:**
```bash
curl -X GET http://localhost:8000/api/v1/conversations/1 \
  -H "Authorization: Bearer $TOKEN"
```

**4. Chat with History:**
```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"question":"Test question","conversation_id":1}'
```

**5. Delete Conversation:**
```bash
curl -X DELETE http://localhost:8000/api/v1/conversations/1 \
  -H "Authorization: Bearer $TOKEN"
```

---

## Database Verification

### Check Database State

**1. Enter backend container:**
```bash
docker exec -it nongtri_backend bash
```

**2. Open SQLite:**
```bash
sqlite3 /app/data/nongtri.db
```

**3. Check tables:**
```sql
.tables
-- Should show: users, conversations, chat_history

.schema conversations
-- Verify table structure

SELECT * FROM conversations;
-- See all conversations

SELECT * FROM chat_history WHERE conversation_id = 1;
-- See messages for conversation 1

.exit
```

---

## Performance Benchmarks

### Expected Performance:
- **Page Load:** < 2 seconds
- **Login:** < 1 second
- **Load Conversations:** < 500ms
- **Load Single Conversation:** < 300ms
- **Send Message:** < 3 seconds (depends on AI)
- **Delete Conversation:** < 500ms

---

## Common Issues & Solutions

### Issue 1: Sidebar Not Showing
**Solution:** Check if user is authenticated
- Verify token in localStorage
- Check browser console for errors
- Verify API returns conversations

### Issue 2: Messages Not Saving
**Solution:** Check authentication
- Verify Bearer token in request headers
- Check backend logs
- Verify database write permissions

### Issue 3: Conversations Not Loading
**Solution:** Check API connection
- Verify backend is running
- Check CORS settings
- Verify auth token is valid

### Issue 4: Delete Not Working
**Solution:** Check permissions
- Verify user owns conversation
- Check backend logs
- Verify API endpoint working

---

## Accessibility Testing

### Keyboard Navigation:
- [ ] Tab through all elements
- [ ] Enter/Space activate buttons
- [ ] Escape closes modals
- [ ] Arrow keys navigate lists

### Screen Reader:
- [ ] All images have alt text
- [ ] Buttons have aria-labels
- [ ] Form inputs have labels
- [ ] Status messages announced

---

## Security Testing

### Verify:
1. **Token Required:** Can't access conversations without auth
2. **User Isolation:** Can only see own conversations
3. **Delete Protection:** Can only delete own conversations
4. **XSS Protection:** Messages properly escaped
5. **CSRF Protection:** Tokens validated

### Test Commands:
```bash
# Try to access without auth (should fail)
curl -X GET http://localhost:8000/api/v1/conversations

# Try to access other user's conversation (should fail)
curl -X GET http://localhost:8000/api/v1/conversations/999 \
  -H "Authorization: Bearer $TOKEN"
```

---

## Load Testing (Optional)

### Create Multiple Conversations:
```bash
for i in {1..50}; do
  curl -X POST http://localhost:8000/api/v1/chat \
    -H "Authorization: Bearer $TOKEN" \
    -H "Content-Type: application/json" \
    -d "{\"question\":\"Test message $i\"}"
done
```

### Verify:
- UI still responsive
- Sidebar scrolling smooth
- No performance degradation

---

## Checklist Summary

### Core Functionality:
- [ ] Guest users can chat (no history)
- [ ] Authenticated users see sidebar
- [ ] First message creates conversation
- [ ] Conversations appear in sidebar
- [ ] Can switch between conversations
- [ ] Can create new conversations
- [ ] Can delete conversations
- [ ] Messages persist after refresh

### UI/UX:
- [ ] Sidebar animations smooth
- [ ] Hover effects work
- [ ] Loading states show
- [ ] Empty states display
- [ ] Active conversation highlighted
- [ ] Mobile responsive
- [ ] User menu works

### Integration:
- [ ] Auth system integrated
- [ ] API calls authenticated
- [ ] conversation_id sent correctly
- [ ] Backend saves messages
- [ ] Database updated correctly

### Edge Cases:
- [ ] Network errors handled
- [ ] Long conversations work
- [ ] Many conversations work
- [ ] Concurrent edits work
- [ ] Logout clears state

---

## Sign-Off

**Tested by:** _________________
**Date:** _________________
**Status:** ☐ Pass  ☐ Fail
**Notes:** _________________

---

## Next Steps After Testing

1. **If all tests pass:**
   - Mark Phase 5 as complete
   - Begin Phase 6 (Integration & Testing)
   - Deploy to staging environment

2. **If issues found:**
   - Document issues
   - Prioritize fixes
   - Re-test after fixes

3. **User Feedback:**
   - Share with test users
   - Collect feedback
   - Plan improvements

---

**Last Updated:** 2025-11-11 13:50
