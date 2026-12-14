import java.util.Scanner;
import java.time.Year;

public class Main {
    public static void main(String[] args) {

        Scanner scanner = new Scanner(System.in);

        System.out.print("Podaj imie: ");
        String name = scanner.nextLine();

        System.out.print("Podaj wiek: ");
        int age = scanner.nextInt();

        int birthYear = Year.now().getValue() - age;

        System.out.println("\nCzesc, " + name + "!");
        System.out.println("Masz " + age + " lat.");
        System.out.println("Twoj przyblizony rocznik to: " + birthYear);

        scanner.close();
    }
}
