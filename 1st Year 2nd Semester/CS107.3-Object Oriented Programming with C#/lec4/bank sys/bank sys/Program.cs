using System;
public class bankaccount
{
    private float balance;
    public bankaccount(float intbalance)
    {
        bankbalance=intbalance;

    }

    public int getbankbalance()
    {
        return bankbalance;
    }
    public void deposit(int amountX)
    {
        bankbalance +=amountX;//prefix
        //bankbalance= bankbalance + amountX;


    }


}
public class owner

{
    public static void Main(string[] args)
    {
        // owner has an instance of the bank acc class
        bankaccount ownersacc = new bankaccount(500);
        Console.Writeline("starting bank balance"+owneracc.getbankbalance());
        Console.Writeline("starting bank balance" + owneracc.bankbalance);


        owneracc.deposit(500);

    }


    

}
