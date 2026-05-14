import java.util.*;
public class b1 {
 public static void main(String[] args) {
 String input = "hello world hello hadoop hello mapreduce world big data hadoop";
 String[] words = input.toLowerCase().split("\\s+");
 Map<String, Integer> wordCount = new HashMap<>();
 for (String word : words) {
 if (wordCount.containsKey(word)) {
 wordCount.put(word, wordCount.get(word) + 1);
 } else {
 wordCount.put(word, 1);
 }
 }
 System.out.println("Word Count Output:\n");
 for (Map.Entry<String, Integer> entry : wordCount.entrySet()) {
 System.out.println(entry.getKey() + " -> " + entry.getValue());
 }
 }
}