import java.util.*;
public class b2 {
 public static List<Map.Entry<String, Integer>> mapper(String[] logs) {
 List<Map.Entry<String, Integer>> mappedData = new ArrayList<>();
 for (String log : logs) {
 String[] parts = log.split(" ");
 if (parts.length > 2) {
 String logLevel = parts[2];
 mappedData.add(new AbstractMap.SimpleEntry<>(logLevel, 1));
 }
 }
 return mappedData;
 }
 public static Map<String, Integer> reducer(List<Map.Entry<String, Integer>> mappedData) {
 Map<String, Integer> reducedData = new HashMap<>();
 for (Map.Entry<String, Integer> entry : mappedData) {
 String key = entry.getKey();
 int value = entry.getValue();
 reducedData.put(key, reducedData.getOrDefault(key, 0) + value);
 }
 return reducedData;
 }
 public static void main(String[] args) {
 String[] logs = {
 "2026-04-20 10:00:01 INFO User logged in",
 "2026-04-20 10:01:15 ERROR Database connection failed",
 "2026-04-20 10:02:10 WARN Disk space low",
 "2026-04-20 10:03:45 INFO File uploaded",
 "2026-04-20 10:04:00 ERROR Timeout occurred",
 "2026-04-20 10:05:30 INFO User logged out"
 };
 List<Map.Entry<String, Integer>> mapped = mapper(logs);
 Map<String, Integer> result = reducer(mapped);
 System.out.println("Log Analysis Result:\n");
 for (Map.Entry<String, Integer> entry : result.entrySet()) {
 System.out.println(entry.getKey() + " -> " + entry.getValue());
 }
 }
}
