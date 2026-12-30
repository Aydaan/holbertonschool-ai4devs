#include <iostream>

using namespace std;

/**
 * main - Prints all array elements
 *
 * Return: Always 0
 */
int main(void)
{
    int numbers[] = {4, 8, 12, 16, 20};
    int size = 5;
    int i;

    cout << "Array elements:" << endl;

    for (i = 0; i <= size; i++)
    {
        cout << numbers[i] << " ";
    }

    cout << endl;

    return (0);
}
