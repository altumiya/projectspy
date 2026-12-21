def display_cars(cars):
    print("\n--- Available Cars ---")
    found = False
    
    for car_id, details in cars.items():
        if details['available']:
            print(f"ID: {car_id} | Car: {details['brand']} {details['model']} | Price per day: ${details['price_per_day']:.2f}")
            found = True
            
    if not found:
        print("No cars are currently available.")

def rent_car(cars, bookings):
    display_cars(cars)
    car_id = input("\nEnter the ID of the car you want to rent: ")
    
    if car_id in cars:
        if cars[car_id]['available']:
            customer_name = input("Enter your name: ")
            days = int(input("How many days do you want to rent it for? "))
            
            total_charge = days * cars[car_id]['price_per_day']
            
            cars[car_id]['available'] = False
            
            bookings[car_id] = {
                'customer_name': customer_name,
                'days': days,
                'total_charge': total_charge
            }
            
            print(f"\nSuccess: You have rented the {cars[car_id]['brand']} {cars[car_id]['model']}.")
            print(f"Total Rental Charge: ${total_charge:.2f}")
        else:
            print("Error: That car is already rented out.")
    else:
        print("Error: Invalid car ID.")

def return_car(cars, bookings):
    """Handles returning a car and displaying the final charge."""
    car_id = input("\nEnter the ID of the car you are returning: ")
    
    if car_id in bookings:
        customer_name = bookings[car_id]['customer_name']
        charge = bookings[car_id]['total_charge']
        
        cars[car_id]['available'] = True
        
        del bookings[car_id]
        
        print(f"\nSuccess: Car returned by {customer_name}.")
        print(f"Please pay the total charge of: ${charge:.2f}")
    else:
        print("Error: No active booking found for this car ID.")

def main():
    cars = {
        '101': {'brand': 'Toyota', 'model': 'Camry', 'price_per_day': 40.0, 'available': True},
        '102': {'brand': 'Honda', 'model': 'Civic', 'price_per_day': 35.0, 'available': True},
        '103': {'brand': 'Ford', 'model': 'Mustang', 'price_per_day': 80.0, 'available': True},
        '104': {'brand': 'Tesla', 'model': 'Model 3', 'price_per_day': 90.0, 'available': True}
    }
    
    bookings = {}
    
    while True:
        print("\n=== Car Rental System ===")
        print("1. Display available cars")
        print("2. Rent a car")
        print("3. Return a car")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            display_cars(cars)
        elif choice == '2':
            rent_car(cars, bookings)
        elif choice == '3':
            return_car(cars, bookings)
        elif choice == '4':
            print("Exiting the Car Rental System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
