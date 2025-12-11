# Testing Guide: Dynamic Translation in Tank List Screen

## Pre-Testing Checklist

- [ ] Flutter project builds without errors
- [ ] `http` package is installed in `pubspec.yaml`
- [ ] Device/emulator is ready
- [ ] Internet connection available (for API translation testing)

## Test Scenarios

### Test 1: Basic Translation (API Success)
**Objective**: Verify MyMemory API translation works

**Steps**:
1. Open Smart Water app
2. Login as Operator
3. Select any AE
4. Click "+" (Add Tank) floating action button
5. In "Add New Tank" dialog, enter: **"Duraisamy Nagar"**
6. Wait for translation preview to appear (should show loading spinner)
7. Verify translation preview shows Tamil text

**Expected Result**:
```
Preview Box shows:
Tamil Translation:
துரைசாமி நகர்
```

**Pass/Fail**: _______________

---

### Test 2: Translation Fallback (No Network)
**Objective**: Verify phonetic fallback works when API unavailable

**Steps**:
1. Turn OFF device/emulator internet connection
2. Open Smart Water app
3. Go to Tank List Screen
4. Click "+" to add new tank
5. Enter: **"Sakthi Nagar"**
6. Wait for translation (should use phonetic fallback)
7. Verify Tamil translation appears

**Expected Result**:
```
Preview shows phonetic transliteration:
சக்தி நகர்
```

**Pass/Fail**: _______________

---

### Test 3: Multiple Translations in Sequence
**Objective**: Test multiple tank additions with translations

**Steps**:
1. Restore internet connection
2. Add Tank 1: "Raja Nagar" → Check translation → Add
3. Add Tank 2: "Krishna Layout" → Check translation → Add
4. Add Tank 3: "Gowri Street" → Check translation → Add
5. Verify all appear in tank list with both English and Tamil names

**Expected Results**:
- Raja Nagar → ராஜா நகர்
- Krishna Layout → கிருஷ்ண லேআউட்
- Gowri Street → கௌரி தெரு

**Pass/Fail**: _______________

---

### Test 4: Empty Input Validation
**Objective**: Verify empty input is handled

**Steps**:
1. Click "+" to add tank
2. Leave tank name field empty
3. Click "Add Tank"

**Expected Result**:
```
SnackBar message: "Please enter a tank name"
Dialog remains open
User can re-enter name
```

**Pass/Fail**: _______________

---

### Test 5: Translation Loading State
**Objective**: Verify loading indicator displays during translation

**Steps**:
1. Click "+" to add tank
2. Type: **"Marudhachaladevar"**
3. Immediately look for loading indicator
4. Watch as preview appears after API response

**Expected Result**:
```
Loading Spinner appears in dialog
"Translating..." text visible
After 1-3 seconds:
Preview shows: மருதசலாதேவர்
```

**Pass/Fail**: _______________

---

### Test 6: Firestore Verification
**Objective**: Verify saved data in Firestore

**Steps**:
1. Add tank: "Test Tank"
2. Let it translate to Tamil
3. Click "Add Tank" to save
4. Open Firebase Console → Firestore
5. Navigate to tanks collection
6. Find the newly added tank document

**Expected Result**:
```json
{
  "englishName": "Test Tank",
  "tamilName": "தெஸ்ட் டாங்க்",
  "assignedAE": "[Selected AE Name]",
  "location": "Zone A"
}
```

**Pass/Fail**: _______________

---

### Test 7: Cancel Dialog
**Objective**: Verify cancel functionality

**Steps**:
1. Click "+" to add tank
2. Enter: "Some Tank Name"
3. Wait for translation preview
4. Click "Cancel"

**Expected Result**:
```
Dialog closes
Tank is NOT added
No Firestore entry created
Tank list remains unchanged
```

**Pass/Fail**: _______________

---

### Test 8: Special Characters
**Objective**: Test handling of special characters in names

**Steps**:
1. Add tank: "Sri. Raja's Tank" (with apostrophe and period)
2. Wait for translation
3. Verify translation handles special characters

**Expected Result**:
```
Translation completes
No errors in console
Proper Tamil output
```

**Pass/Fail**: _______________

---

### Test 9: Long Tank Names
**Objective**: Test with longer tank names

**Steps**:
1. Add tank: "Bangalore Water Supply Tank Complex Main Reservoir"
2. Wait for translation
3. Verify preview box displays full translation

**Expected Result**:
```
Translation completes
Full text visible in preview
No truncation issues
```

**Pass/Fail**: _______________

---

### Test 10: Tank List Display
**Objective**: Verify added tanks display correctly in list

**Steps**:
1. Add 3 tanks with translations using Tests 1-2
2. Return to Tank List Screen main view
3. Verify all tanks appear in list
4. Tap on each tank to see details

**Expected Result**:
```
Tank 1: "Duraisamy Nagar" displays
Tank 2: "Sakthi Nagar" displays
Tank 3: "Test Tank" displays
Can tap to view details
```

**Pass/Fail**: _______________

---

## Performance Tests

### Test P1: API Response Time
**Objective**: Measure translation response time

**Steps**:
1. Note time when entering tank name
2. Start stopwatch
3. Wait for translation preview to appear
4. Stop stopwatch

**Expected Result**:
```
Response time: 1-3 seconds typical
Maximum: 10 seconds (timeout)
```

**Actual Time**: _______________ seconds

---

### Test P2: Concurrent Dialog Operations
**Objective**: Verify only one translation at a time

**Steps**:
1. Open "Add Tank" dialog
2. Enter name 1
3. Rapidly delete and enter different name 2
4. Verify UI updates correctly

**Expected Result**:
```
Only current name gets translated
Previous translation cleared
No errors or conflicts
```

**Pass/Fail**: _______________

---

## UI/UX Tests

### Test U1: Dialog Styling
**Objective**: Verify UI looks clean and professional

**Checks**:
- [ ] Title "Add New Tank" is visible
- [ ] Input field has proper hint text
- [ ] Translation preview box is styled nicely
- [ ] Loading spinner is centered
- [ ] Buttons are properly styled
- [ ] Text is readable
- [ ] Dialog is appropriately sized

**Issues Found**: _____________________

---

### Test U2: Error Messaging
**Objective**: Verify error messages are clear

**Steps**:
1. Try different error scenarios:
   - Empty input
   - Network timeout (disable internet 10+ seconds)
   - Invalid input

**Expected Result**:
```
Clear SnackBar messages for each scenario
User understands what went wrong
Can retry without re-opening app
```

**Pass/Fail**: _______________

---

## Integration Tests

### Test I1: No Side Effects on Tank Details
**Objective**: Verify Tank Details Screen unaffected

**Steps**:
1. Add a tank using new translation feature
2. Click on tank in list to open Tank Details
3. Verify all Tank Details features work:
   - View tank information
   - See valve names
   - Edit tank details

**Expected Result**:
```
Tank Details opens normally
All valve translations still work
No errors or interference
```

**Pass/Fail**: _______________

---

### Test I2: Tank Deletion
**Objective**: Verify deletion works with new translated tanks

**Steps**:
1. Add a tank with translation
2. In Tank List, swipe or delete the new tank
3. Confirm deletion

**Expected Result**:
```
Tank deleted successfully
Firestore document removed
List updates correctly
```

**Pass/Fail**: _______________

---

## Regression Tests

### Test R1: Existing Tanks Still Work
**Objective**: Ensure old tanks unaffected

**Steps**:
1. Select AE that has existing tanks
2. Verify all existing tanks still display
3. Click on each to view details
4. Add a new tank with translation

**Expected Result**:
```
Old tanks work normally
New tank added alongside old ones
No conflicts or data loss
```

**Pass/Fail**: _______________

---

### Test R2: Other AE Functions
**Objective**: Verify other AE operations unchanged

**Steps**:
1. Switch between different AEs
2. Verify tank lists show correctly
3. Add/delete tanks under different AEs

**Expected Result**:
```
AE switching works
Tank lists isolated per AE
No cross-contamination
```

**Pass/Fail**: _______________

---

## Browser/Network Tests

### Test N1: Network Interruption During Translation
**Objective**: Test timeout handling

**Steps**:
1. Start adding a tank
2. After entering name, disable internet
3. Wait 15+ seconds

**Expected Result**:
```
After 10-second timeout
Automatically falls back to phonetic
User sees Tamil translation
Dialog allows save with phonetic
```

**Pass/Fail**: _______________

---

### Test N2: Slow Network (Simulated)
**Objective**: Test behavior on slow connections

**Steps**:
1. Use Chrome DevTools to throttle network (Slow 4G)
2. Add tank and wait for translation
3. Verify UI remains responsive

**Expected Result**:
```
Loading indicator continues spinning
Takes longer but completes
No app freezing
```

**Pass/Fail**: _______________

---

## Summary Test Results

| Test Category | Passed | Failed | Notes |
|---|---|---|---|
| Basic Functionality | ___ | ___ | |
| Fallback/Error Handling | ___ | ___ | |
| Performance | ___ | ___ | |
| UI/UX | ___ | ___ | |
| Integration | ___ | ___ | |
| Regression | ___ | ___ | |
| Network | ___ | ___ | |

**Overall Status**: ⬜ Not Started / 🟡 In Progress / ✅ Complete / ❌ Issues Found

**Total Passed**: _____ / _____  
**Total Failed**: _____ / _____  
**Success Rate**: _____ %

---

## Issues & Bug Reports

### Issue #1
**Test**: _____________________  
**Expected**: _____________________  
**Actual**: _____________________  
**Severity**: [ ] Critical [ ] High [ ] Medium [ ] Low  
**Reproducible**: [ ] Always [ ] Sometimes [ ] Never

---

### Issue #2
**Test**: _____________________  
**Expected**: _____________________  
**Actual**: _____________________  
**Severity**: [ ] Critical [ ] High [ ] Medium [ ] Low  
**Reproducible**: [ ] Always [ ] Sometimes [ ] Never

---

## Sign-Off

**Tested By**: _____________________  
**Date**: _____________________  
**Device/Emulator**: _____________________  
**OS Version**: _____________________  
**Flutter Version**: _____________________  
**Overall Result**: [ ] ✅ PASS [ ] ❌ FAIL [ ] 🟡 CONDITIONAL

**Comments**: 
_____________________________________________________________________________
_____________________________________________________________________________

**Approver**: _____________________ **Date**: _____________________
