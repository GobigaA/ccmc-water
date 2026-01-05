# Valve Monitoring - Quick Testing Guide

## 🚀 Quick Test (2 Minutes for Testing)

For quick testing during development, you can temporarily change the timer duration:

### Temporary Change for Testing
In `lib/services/valve_monitoring_service.dart`, line 62:
```dart
// PRODUCTION (2 hours)
_activeTimers[valveId] = Timer(const Duration(hours: 2), () {

// TESTING (2 minutes) - Change to this for quick testing
_activeTimers[valveId] = Timer(const Duration(minutes: 2), () {
```

**⚠️ IMPORTANT: Change back to `hours: 2` before production deployment!**

## 📋 Test Scenarios

### Test 1: Basic Alert (2 minutes)
1. Open app and login as operator
2. Navigate to any tank
3. Turn ON any valve (take photo)
4. Wait 2 minutes
5. ✅ **Expected**: Notification appears with sound + vibration

### Test 2: Alert Only Once
1. Turn ON valve
2. Wait 2 minutes → Get alert
3. Wait another 2 minutes
4. ✅ **Expected**: No second alert (only one per cycle)

### Test 3: OFF Before Alert
1. Turn ON valve
2. Wait 1 minute
3. Turn OFF valve
4. Wait 2 more minutes
5. ✅ **Expected**: No alert (monitoring stopped)

### Test 4: Background Mode
1. Turn ON valve
2. Press Home button (app goes to background)
3. Wait 2 minutes
4. ✅ **Expected**: Notification appears even in background

### Test 5: App Closed
1. Turn ON valve
2. Close app completely (swipe away from recent apps)
3. Wait 2 minutes
4. ✅ **Expected**: Notification appears even when app is closed

### Test 6: Multiple Valves
1. Turn ON Valve A
2. Wait 30 seconds
3. Turn ON Valve B
4. Wait 2 minutes from Valve A ON time
5. ✅ **Expected**: Alert for Valve A
6. Wait 30 more seconds
7. ✅ **Expected**: Alert for Valve B

### Test 7: App Restart
1. Turn ON valve
2. Wait 30 seconds
3. Close and restart app
4. Wait remaining time (1.5 minutes)
5. ✅ **Expected**: Alert still triggers

## 🔍 Debugging

### Check Logs
Look for these messages in Android Studio / VS Code console:

**When valve turned ON:**
```
⏱️ Starting 2-hour monitoring for valve: {valveId}
👤 Operator: {name} ({phone})
```

**When valve turned OFF:**
```
⏹️ Stopping monitoring for valve: {valveId}
```

**When alert triggers:**
```
⚠️ ALERT: Valve {valveId} has been ON for 2+ hours!
📧 Sending notification to: {name}
✅ Notification sent successfully
```

### Common Issues

**Issue**: No notification appears
**Solution**: 
- Check notification permissions in Android settings
- Verify `POST_NOTIFICATIONS` permission in AndroidManifest.xml
- Check if Do Not Disturb is enabled

**Issue**: Timer doesn't work
**Solution**:
- Check service initialization in main.dart
- Verify no errors in console logs
- Restart app completely

**Issue**: Alert after turning OFF
**Solution**:
- Check `stopMonitoring()` is called in `_updateValveStatus()`
- Verify Firebase update includes status change

## 📱 Notification Appearance

**Title**: ⚠️ Valve Alert - 2 Hours ON

**Message**: Valve has been ON for more than 2 hours. Please check and turn OFF if needed!

**Behavior**:
- 🔊 Sound plays
- 📳 Device vibrates
- 📱 Full-screen notification (high priority)
- 🔔 Appears in notification tray

## ✅ Production Checklist

Before deploying to production:

- [ ] Change timer back to `Duration(hours: 2)`
- [ ] Test with actual 2-hour duration (or at least 10-15 minutes)
- [ ] Verify notification permissions are granted
- [ ] Test on multiple devices
- [ ] Test with multiple operators
- [ ] Verify Firebase data is correct
- [ ] Check battery optimization settings
- [ ] Test in low battery mode
- [ ] Verify no memory leaks

## 🎯 Success Criteria

✅ Notification appears exactly 2 hours after valve ON
✅ Only one notification per ON cycle
✅ Works in background and when app is closed
✅ Correct operator receives the alert
✅ Sound and vibration work
✅ No impact on other app features
✅ No crashes or errors

## 📞 Support

If issues persist:
1. Check Firebase Console for valve data
2. Review Android logs: `adb logcat | grep Flutter`
3. Verify notification channel is created
4. Test on different Android versions
5. Check device notification settings

---

**Remember**: This is a production-critical feature. Test thoroughly before deployment!
