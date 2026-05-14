public class WeatherAnalysisOnline {
 public static void main(String[] args) {
 String[] weatherData = {
 "2026-04-20 Pune 32 18 12",
 "2026-04-20 Mumbai 30 24 10",
 "2026-04-20 Delhi 35 20 8",
 "2026-04-21 Pune 33 19 14",
 "2026-04-21 Mumbai 29 25 11",
 "2026-04-21 Delhi 36 21 9",
 "2026-04-22 Pune 31 17 13",
 "2026-04-22 Mumbai 28 23 12",
 "2026-04-22 Delhi 34 19 7"
 };
 double totalTemp = 0;
 double totalDew = 0;
 double totalWind = 0;
 int count = 0;
 for (String record : weatherData) {
 String[] parts = record.split(" ");
 if (parts.length == 5) {
 double temp = Double.parseDouble(parts[2]);
 double dew = Double.parseDouble(parts[3]);
 double wind = Double.parseDouble(parts[4]);
 totalTemp += temp;
 totalDew += dew;
 totalWind += wind;
 count++;
 }
 }
 double avgTemp = totalTemp / count;
 double avgDew = totalDew / count;
 double avgWind = totalWind / count;
 System.out.println("Weather Data Analysis:\n");
 System.out.println("Average Temperature: " + avgTemp + " C");
 System.out.println("Average Dew Point: " + avgDew + " C");
 System.out.println("Average Wind Speed: " + avgWind + " km/h");
 }
}