#include <iostream>
#include <cstdlib>

using namespace std;

// 🔹 Block port (INPUT rule)
void blockPort(int port) {
    string cmd = "sudo iptables -A INPUT -p tcp --dport "
                 + to_string(port) + " -j DROP";

    system(cmd.c_str());

    cout << "[BLOCKED] Port " << port << endl;
}

// 🔹 Unblock port (remove rule)
void unblockPort(int port) {
    string cmd = "sudo iptables -D INPUT -p tcp --dport "
                 + to_string(port) + " -j DROP";

    system(cmd.c_str());

    cout << "[UNBLOCKED] Port " << port << endl;
}

// 🔹 Main menu
int main() {
    int choice, port;

    while (true) {
        cout << "\n===== IPTABLES FIREWALL =====\n";
        cout << "1. Block port\n";
        cout << "2. Unblock port\n";
        cout << "3. Exit\n";
        cout << "Choose: ";
        cin >> choice;

        if (cin.fail()) {
            cin.clear();
            cin.ignore(1000, '\n');
            cout << "Invalid input!\n";
            continue;
        }

        if (choice == 1) {
            cout << "Enter port: ";
            cin >> port;

            if (port <= 0) {
                cout << "Invalid port!\n";
                continue;
            }

            blockPort(port);
        }
        else if (choice == 2) {
            cout << "Enter port: ";
            cin >> port;

            if (port <= 0) {
                cout << "Invalid port!\n";
                continue;
            }

            unblockPort(port);
        }
        else if (choice == 3) {
            cout << "Exiting...\n";
            break;
        }
        else {
            cout << "Invalid choice!\n";
        }
    }

    return 0;
}