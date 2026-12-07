using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;

//class class name
class EncapData
{
    //field/feature/variable of a class
    // access specifier data_type variable_Name
    private float radius;
    private double pi = 3.141;
    // defining a method
    public float getRadius()
    {  return radius; 
    }
    public void setRadius(float radius)
        { this.radius = radius;




}
    class program
    {
        //main function
        public static void Main(string[] args)
        {
            //user inputs -> always taken in as strings
            Console.WriteLine("Enter Radius :");
            float myradius = float.Parse(Console.ReadLine());
            // obj of a class
            EncapData encap = new EncapData();
            encap.setRadius(myradius);
            Console.WriteLine("Radius" + encap.getRadius());




            //output/prints
            //console.WriteLine()


        }
    }
}