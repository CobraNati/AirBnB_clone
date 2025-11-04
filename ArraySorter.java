public class ArraySorter {
    public static void main(String[] args) {
        // Store the given values in an array
        double[] numbers = {2.5, 7.0, 6.0, 5.8, 1.5, 9.5, 10.5};
        
        // Display the original array
        System.out.println("Original array:");
        for (int i = 0; i < numbers.length; i++) {
            System.out.print(numbers[i] + " ");
        }
        System.out.println();
        
        // Sort the array in ascending order using bubble sort
        // Bubble sort is beginner-friendly and easy to understand
        for (int i = 0; i < numbers.length; i++) {
            for (int j = i + 1; j < numbers.length; j++) {
                // If current number is greater than next number, swap them
                if (numbers[i] > numbers[j]) {
                    double temp = numbers[i];
                    numbers[i] = numbers[j];
                    numbers[j] = temp;
                }
            }
        }
        
        // Display the sorted array
        System.out.println("\nSorted array (ascending order):");
        for (int i = 0; i < numbers.length; i++) {
            System.out.print(numbers[i] + " ");
        }
        System.out.println();
    }
}
