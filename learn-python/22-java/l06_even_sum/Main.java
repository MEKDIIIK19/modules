
import java.util.Scanner;

public class Main {
    static Integer parse(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            return null;
        }
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        for (int i = 0; i < 2; i++) {
            String line = scanner.nextLine();
            Integer n = parse(line);

            if (n == null) {
                System.out.println("Not a number");
            } else {
                System.out.println(n * 2);
            }
        }
    }
}
