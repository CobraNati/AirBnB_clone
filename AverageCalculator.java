import java.util.Scanner;

public class AverageCalculator {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        // Ask user how many numbers they want to enter
        System.out.print("How many numbers do you want to enter? ");
        int n = scanner.nextInt();
        
        // Create an array to store the numbers
        double[] numbers = new double[n];
        
        // Read n numbers from the user
        System.out.println("Enter " + n + " numbers:");
        for (int i = 0; i < n; i++) {
            System.out.print("Number " + (i + 1) + ": ");
            numbers[i] = scanner.nextDouble();
        }
        
        // Calculate the sum of all numbers
        double sum = 0;
        for (int i = 0; i < n; i++) {
            sum = sum + numbers[i];
        }
        
        // Calculate the average
        double average = sum / n;
        
        // Count how many numbers are below the average
        int belowAverageCount = 0;
        for (int i = 0; i < n; i++) {
            if (numbers[i] < average) {
                belowAverageCount++;
            }
        }
        
        // Display the results
        System.out.println("\n--- Results ---");
        System.out.println("Average: " + average);
        System.out.println("Numbers below average: " + belowAverageCount);
        
        scanner.close();
    }
}
