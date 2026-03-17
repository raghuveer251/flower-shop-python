#Final project for flowershop python program 
class Flower_shop:
    def __init__(self):
        self.flower = {
            "lilly" : 60,
            "jasmine" : 80,
            "pink rose" : 100,
            "rose" : 120,
            "tulip" : 150
        }
        self.bouquet = {
            "small_bouquet" : 150,
            "medium_bouquet" : 200,
            "large_bouquet" : 250,
        }
        self.custom = {
            "small" : 350,
            "medium" : 450,
            "large" : 500
            }
        self.total_flower_bill = 0
        self.total_bouquet_bill = 0
        self.total_custom_bill = 0
        self.total_bill = 0
    
    def show_menu(self):
        print("\n Welcome to the Elysium flower shop")
        print("\n *****Type of flowers*****")
        print(" ------------------------------")
        print(" Flower Type | Price")
        print(" ------------------------------")
        for item, price in self.flower.items():
            print(f"{item :<15}|${price:>3}")
        print("\n *****Type of bouquet*****")
        print("\n contains mixed flowers and wrappers")
        print(" ------------------------------")
        print(" Bouquet Type | Price")
        print(" ------------------------------")
        for item, price in self.bouquet.items():
            print(f"{item :<15}|${price:>3}")
            
        print("\n for custom bouquet please choose from fallowing")
        print("------------------------------------")
        print(" ***** type of custom bouquet*****")
        print("------------------------------------")
        for item ,price in self.custom.items():            
            print(f"{item:<15}|{price:>3}")

    def take_order(self):
        while True:
            item = input("\n Enter item name (or type 'done' to check out):")

            if item == "done":
                break
            

            if item in self.flower:
                quantity = int(input("Enter quantity you need: "))
                cost_flower = self.flower[item] * quantity
                self.total_flower_bill += cost_flower
                print(f"added {quantity} {item}(s) - ${cost_flower}")
                continue
                
            if item in self.bouquet:
                quantity_one = int(input("Enter quantity of bouquet do you need:"))
                cost_bouquet = self.bouquet[item] * quantity_one
                self.total_bouquet_bill += cost_bouquet
                print(f"added {quantity_one} {item}(s) - ${cost_bouquet}")
                continue
            
            if item in self.custom:
                flower_type1 = input("Enter type of flower to add(rose/lilly/jasmine/tulip:")
                flower_type2 = input("do you want to add more (yes/no):")
                if flower_type2 == "yes":
                    input("flower name to add:")
                elif flower_type2 == "no":
                    print("thank you for choosing and move on next")
                qty = int(input("enter quantity of flowers to add in numbers:"))
                colour = input("enter wrapper colour(gold/silver/merun red/blue):")
                cost_custom = self.custom[item]
                self.total_custom_bill += cost_custom
                print("\n")
                print(f"your custom bouquet contains {flower_type1}{flower_type2} flower,{colour} colour wrapper and cost :${cost_custom}")
            else:
                print("you entered item is not available")

    def membership(self):
        mem = input(f"\n you have a membership in this shop:(yes/no)")
        if mem == "yes":
            int(input("Enter your membership id number:"))
            print("your membership details verfied and your eligible for 5% discount")
            print(f"\n total amount to pay: ${(self.total_flower_bill + self.total_bouquet_bill + self.total_custom_bill )}")
            
            
        elif mem == "no":
            print(f"\n final bill including GST 5%")
            print(f"\n total amount to pay: ${(self.total_flower_bill + self.total_bouquet_bill + self.total_custom_bill)+(self.total_flower_bill * 0.05 + self.total_bouquet_bill * 0.05 +self.total_custom_bill * 0.05)}")
        
    def show_bill(self):
        pay = input("you want to pay by cash or online payment:")
        if pay == "cash":
            print("thank you for choosing")
        else:
            print("here is the scanner please scan to pay")
        #if mem == yes:
           # print(f"\n total amount to pay {(self.total_flower_bill + self.total_bouquet_bill + self.total_custom_bill )} + {(self.total_flower_bill * 0.05 + self.total_bouquet_bill * 0.05 + self.total_custom_bill * 0.05)}")
        #elif mem == no:
         #   print(f"\n total amount to pay: {(self.total_flower_bill + self.total_bouquet_bill + self.total_custom_bill )}")
        print("\n thank you visit again")

shop = Flower_shop()
shop.show_menu()
shop.take_order()
shop.membership()
shop.show_bill()
        
        
            
