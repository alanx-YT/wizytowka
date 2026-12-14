
#include <iostream>
#include <vector>
#include <string>
#include <iomanip>

using namespace std;

int main() {
    double balance = 1000.00;
    vector<string> history;

    int choice;

    cout << "========================\n";
    cout << "       MINI BANK\n";
    cout << "========================\n";

    do {
        cout << "\n1. Stan konta";
        cout << "\n2. Wplac pieniadze";
        cout << "\n3. Wyplac pieniadze";
        cout << "\n4. Historia operacji";
        cout << "\n0. Wyjscie";

        cout << "\n\nWybierz opcje: ";
        cin >> choice;

        switch (choice) {

        case 1:
            cout << fixed << setprecision(2);
            cout << "\nTwoje saldo: " << balance << " PLN\n";
            break;

        case 2: {
            double amount;

            cout << "Ile wplacasz? ";
            cin >> amount;

            if (amount > 0) {
                balance += amount;

                history.push_back(
                    "Wplata: +" + to_string(amount) + " PLN"
                );

                cout << "Wplata zakonczona!\n";
            } else {
                cout << "Niepoprawna kwota!\n";
            }

            break;
        }

        case 3: {
            double amount;

            cout << "Ile wyplacasz? ";
            cin >> amount;

            if (amount <= 0) {
                cout << "Niepoprawna kwota!\n";
            }
            else if (amount > balance) {
                cout << "Brak wystarczajacych srodkow!\n";
            }
            else {
                balance -= amount;

                history.push_back(
                    "Wyplata: -" + to_string(amount) + " PLN"
                );

                cout << "Wyplata zakonczona!\n";
            }

            break;
        }

        case 4:
            cout << "\n--- HISTORIA ---\n";

            if (history.empty()) {
                cout << "Brak operacji.\n";
            }

            for (const string& operation : history) {
                cout << operation << endl;
            }

            break;

        case 0:
            cout << "\nDziekujemy za skorzystanie z Mini Bank!\n";
            break;

        default:
            cout << "Nieznana opcja!\n";
        }

    } while (choice != 0);

    return 0;
}
