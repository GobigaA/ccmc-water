
# Script to enhance meter readings functionality
import re

# Read the file
file_path = r'c:\Users\Gobiga\Desktop\ccmc water\smart-water\lib\screens\admin\advanced_reports_screen.dart'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace the entire _getMeterReadingsData method
old_method = r'''Future<List<Map<String, dynamic>>> _getMeterReadingsData\(
      DateTime startDate, DateTime endDate\) async \{
    try \{
      final readings =
          await FirebaseFirestore\.instance\.collection\('meter_readings'\)\.get\(\);

      final reportData = <Map<String, dynamic>>\[\];
      // Create date boundaries - include full start and end dates
      final adjustedStartDate = DateTime\(startDate\.year, startDate\.month, startDate\.day\);
      final adjustedEndDate = DateTime\(endDate\.year, endDate\.month, endDate\.day, 23, 59, 59\);

      // Filter readings by date range in memory
      final filteredReadings = readings\.docs\.where\(\(doc\) \{
        final data = doc\.data\(\);
        final dateField = data\['date'\];

        if \(dateField == null \|\| dateField\.toString\(\)\.isEmpty\) return false;

        try \{
          // Parse DD/MM/YYYY format
          final parts = dateField\.toString\(\)\.split\('\/'\);
          if \(parts\.length != 3\) return false;
          
          final day = int\.tryParse\(parts\[0\]\);
          final month = int\.tryParse\(parts\[1\]\);
          final year = int\.tryParse\(parts\[2\]\);
          
          if \(day == null \|\| month == null \|\| year == null\) return false;
          
          final readingDate = DateTime\(year, month, day\);
          return !readingDate\.isBefore\(adjustedStartDate\) &&
              !readingDate\.isAfter\(adjustedEndDate\);
        \} catch \(e\) \{
          return false;
        \}
      \}\)\.toList\(\);

      // Sort by date in descending order
      filteredReadings\.sort\(\(a, b\) \{
        final aData = a\.data\(\);
        final bData = b\.data\(\);
        final aDate = aData\['date'\]?\.toString\(\) \?\? '';
        final bDate = bData\['date'\]?\.toString\(\) \?\? '';

        return bDate\.compareTo\(aDate\);
      \}\);

      for \(var reading in filteredReadings\) \{
        final data = reading\.data\(\);
        final tankDoc = await FirebaseFirestore\.instance
            \.collection\('tanks'\)
            \.doc\(data\['tank_id'\]\)
            \.get\(\);

        String tankName = 'Unknown Tank';
        if \(tankDoc\.exists\) \{
          tankName = tankDoc\.data\(\)\?\['name'\] \?\? 'Unknown Tank';
        \}

        // Get operator name from reading document - check multiple possible field names
        String operatorName = '';
        if \(data\.containsKey\('operator_name'\) && data\['operator_name'\] != null\) \{
          operatorName = data\['operator_name'\]\.toString\(\)\.trim\(\);
        \} else if \(data\.containsKey\('operatorName'\) && data\['operatorName'\] != null\) \{
          operatorName = data\['operatorName'\]\.toString\(\)\.trim\(\);
        \} else if \(data\.containsKey\('operator'\) && data\['operator'\] != null\) \{
          operatorName = data\['operator'\]\.toString\(\)\.trim\(\);
        \}
        
        if \(operatorName\.isEmpty\) \{
          operatorName = 'Unknown Operator';
        \}

        reportData\.add\(\{
          'tank_name': tankName,
          'reading': data\['meter reading'\]\?\.toString\(\) \?\? data\['reading'\]\?\.toString\(\) \?\? '0',
          'operator_name': operatorName,
          'date': data\['date'\]\?\.toString\(\) \?\? 'Unknown',
          'time': data\['time'\]\?\.toString\(\) \?\? 'Unknown',
          'date_time': '\$\{data\['date'\]\?\.toString\(\) \?\? 'Unknown'\} \$\{data\['time'\]\?\.toString\(\) \?\? 'Unknown'\}',
        \}\);
      \}
      return reportData;
    \} catch \(e\) \{
      // Return empty list on error
      return \[\];
    \}
  \}'''

print(f"Original method length pattern would match: {len(old_method)} chars")
print("Regex pattern created but too complex for direct replacement")
print("Switching to line-by-line approach instead")

# Split file into lines
lines = content.split('\n')

# Find the method line number
method_start = -1
for i, line in enumerate(lines):
    if 'Future<List<Map<String, dynamic>>> _getMeterReadingsData' in line:
        method_start = i
        print(f"Method starts at line {i}")
        break

if method_start >= 0:
    # Find the end of the method (closing brace at method level)
    brace_count = 0
    method_end = -1
    
    for i in range(method_start, len(lines)):
        line = lines[i]
        brace_count += line.count('{')
        brace_count -= line.count('}')
        
        # Method ends when we return to 0 braces after the opening
        if i > method_start and brace_count == 0:
            method_end = i
            print(f"Method ends at line {i}")
            break
    
    if method_end > 0:
        # Extract current method
        current_method = '\n'.join(lines[method_start:method_end+1])
        print(f"\nCurrent method ({method_end - method_start + 1} lines):")
        print("=" * 80)
        for i in range(method_start, min(method_start + 20, method_end + 1)):
            print(f"{i}: {lines[i]}")
        print("...")
else:
    print("Could not find _getMeterReadingsData method")

