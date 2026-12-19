using System;

class Program
{
    static void Main()
    {
        int n = 10;
        int total = 0;

        for (int i = 1; i <= n; i++)
        {
            if (i % 2 == 0)
            {
                Console.WriteLine(i);
                total += i;
            }
        }

        Console.WriteLine(total);
    }
}