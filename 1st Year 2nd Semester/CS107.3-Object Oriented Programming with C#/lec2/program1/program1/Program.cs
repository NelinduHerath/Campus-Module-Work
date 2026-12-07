    

using System;

public class Vehicle
{
    public string brand;
    public int n_wheels;
    public string soundText;

    public void sound()
    {
        Console.WriteLine(soundText);
    }
}

public class Program
{
    public static void Main(string[] args)
    {
        Vehicle car = new Vehicle();
        car.brand = "BMW";
        car.n_wheels = 4;
        car.soundText = "Vroom!";

        Vehicle tipper = new Vehicle();
        tipper.brand = "somebrand";
        tipper.n_wheels = 6;
        tipper.soundText = "Beep beep!";

        Console.WriteLine($"Car brand: {car.brand}");
        Console.WriteLine($"Car n_wheels: {car.n_wheels}");
        Console.Write("Car sounds: ");
        car.sound();

        Console.WriteLine($"Tipper brand: {tipper.brand}");
        Console.WriteLine($"Tipper n_wheels: {tipper.n_wheels}");
        Console.Write("Tipper sounds: ");
        tipper.sound();
    }
}
