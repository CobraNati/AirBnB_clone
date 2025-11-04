import java.util.Scanner;

public class BestTestValues {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        
        // Create an array to store 6 test values
        double[] testValues = new double[6];
        
        // Read 6 test values from the user
        System.out.println("Enter 6 test values:");
        for (int i = 0; i < 6; i++) {
            System.out.print("Test value " + (i + 1) + ": ");
            testValues[i] = scanner.nextDouble();
        }
        
        // Sort the array in descending order to find the best 3 values
        // Using simple bubble sort (beginner-friendly)
        for (int i = 0; i < 6; i++) {
            for (int j = i + 1; j < 6; j++) {
                // If current value is smaller than next value, swap them
                if (testValues[i] < testValues[j]) {
                    double temp = testValues[i];
                    testValues[i] = testValues[j];
                    testValues[j] = temp;
                }
            }
        }
        
        // Display the 3 best test values (first 3 elements after sorting)
        System.out.println("\n--- The 3 Best Test Values ---");
        for (int i = 0; i < 3; i++) {
            System.out.println("Best value " + (i + 1) + ": " + testValues[i]);
        }
        
        scanner.close();
    }
}
