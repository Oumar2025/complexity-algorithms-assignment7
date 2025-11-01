def greedy_coin_change():
    """
    Coin Change Problem using Greedy Algorithm
    """
    print("=" * 50)
    print("COIN CHANGE - GREEDY ALGORITHM")
    print("=" * 50)
    
    # Input amount of money
    amount = int(input("Enter the amount of money: "))
    
    # Input coin values
    coins_input = input("Enter coin values (space separated, e.g., 1000 500 200 100 50): ")
    coins = list(map(int, coins_input.split()))
    
    # Sort coins in descending order (big to small)
    coins.sort(reverse=True)
    print(f"\nCoins available (sorted): {coins}")
    
    # Greedy algorithm
    coin_combination = {}
    remaining_amount = amount
    total_coins = 0
    
    print(f"\nAmount to change: {amount}")
    print("-" * 30)
    
    for coin in coins:
        if remaining_amount >= coin:
            count = remaining_amount // coin
            coin_combination[coin] = count
            total_coins += count
            remaining_amount -= count * coin
            print(f"Use {count} coin(s) of {coin}")
    
    # Display results
    print("\n" + "=" * 30)
    print("FINAL RESULTS:")
    print("=" * 30)
    print("Coin Combination:")
    for coin, count in sorted(coin_combination.items(), reverse=True):
        print(f"  {coin}: {count} coin(s)")
    
    print(f"\nTotal number of coins: {total_coins}")
    
    if remaining_amount > 0:
        print(f"⚠️  Warning: {remaining_amount} cannot be changed with given coins!")
    
    return coin_combination, total_coins

def activity_selection():
    """
    Activity Selection Problem with two different strategies
    """
    print("\n" + "=" * 60)
    print("PROBLEM 2: ACTIVITY SELECTION")
    print("=" * 60)
    
    # Given activities [Activity, Start, Finish]
    activities = [
        ['A', 1, 4],
        ['B', 3, 5],
        ['C', 0, 6],
        ['D', 5, 7],
        ['E', 8, 9],
        ['F', 5, 9]
    ]
    
    print("Given Activities:")
    print("Activity | Start | Finish | Duration")
    print("-" * 35)
    for activity in activities:
        duration = activity[2] - activity[1]
        print(f"    {activity[0]}    |   {activity[1]}   |   {activity[2]}    |    {duration}")
    
    # Strategy 1: Based on finish time
    def select_by_finish_time(activities):
        # Sort by finish time
        sorted_activities = sorted(activities, key=lambda x: x[2])
        selected = []
        last_finish = -1
        
        for activity in sorted_activities:
            if activity[1] >= last_finish:  # No overlap
                selected.append(activity)
                last_finish = activity[2]
        
        return selected
    
    # Strategy 2: Based on duration (finish - start)
    def select_by_duration(activities):
        # Add duration to each activity
        activities_with_duration = [activity + [activity[2] - activity[1]] for activity in activities]
        # Sort by duration
        sorted_activities = sorted(activities_with_duration, key=lambda x: x[3])
        selected = []
        last_finish = -1
        
        for activity in sorted_activities:
            if activity[1] >= last_finish:  # No overlap
                selected.append(activity)
                last_finish = activity[2]
        
        return selected
    
    # Apply both strategies
    result1 = select_by_finish_time(activities)
    result2 = select_by_duration(activities)
    
    # Display results
    print("\n" + "=" * 40)
    print("STRATEGY 1: Based on Finish Time")
    print("=" * 40)
    print("Selected Activities:")
    for activity in result1:
        print(f"  {activity[0]} (Start: {activity[1]}, Finish: {activity[2]})")
    print(f"Total activities: {len(result1)}")
    
    print("\n" + "=" * 40)
    print("STRATEGY 2: Based on Duration")
    print("=" * 40)
    print("Selected Activities:")
    for activity in result2:
        duration = activity[2] - activity[1]
        print(f"  {activity[0]} (Start: {activity[1]}, Finish: {activity[2]}, Duration: {duration})")
    print(f"Total activities: {len(result2)}")
    
    # Comparison
    print("\n" + "=" * 50)
    print("COMPARISON RESULTS")
    print("=" * 50)
    print(f"Finish Time Strategy: {len(result1)} activities")
    print(f"Duration Strategy: {len(result2)} activities")
    
    if len(result1) == len(result2):
        print("✅ Both strategies select the SAME number of activities!")
    else:
        print("❌ Strategies select DIFFERENT numbers of activities!")
    
    return result1, result2

def sjf_scheduling():
    """
    Shortest Job First Scheduling Algorithm
    """
    print("\n" + "=" * 50)
    print("PROBLEM 3: SHORTEST JOB FIRST SCHEDULING")
    print("=" * 50)
    
    # Given service times
    schedule = [5, 10, 3, 8, 2]
    print(f"Original service times: {schedule}")
    
    # Sort by shortest job first
    sorted_schedule = sorted(schedule)
    print(f"Sorted (SJF): {sorted_schedule}")
    
    # Calculate completion times and total time in system
    completion_times = []
    current_time = 0
    total_time_in_system = 0
    
    print("\nCalculation Process:")
    print("Job | Service Time | Start Time | Completion Time | Time in System")
    print("-" * 65)
    
    for i, service_time in enumerate(sorted_schedule):
        start_time = current_time
        completion_time = current_time + service_time
        time_in_system = completion_time  # For SJF, time in system = completion time
        
        completion_times.append(completion_time)
        total_time_in_system += time_in_system
        current_time = completion_time
        
        print(f" {i+1}  |      {service_time:2d}      |     {start_time:2d}     |        {completion_time:2d}        |       {time_in_system:2d}")
    
    # Calculate averages
    average_time = total_time_in_system / len(schedule)
    
    # Display results
    print("\n" + "=" * 40)
    print("FINAL RESULTS:")
    print("=" * 40)
    print(f"Total time in system: {total_time_in_system}")
    print(f"Average time in system: {average_time:.2f}")
    
    return sorted_schedule, total_time_in_system, average_time

def main():
    """
    Main program that runs all three problems
    """
    print("COMPLEXITY ALGORITHM - ASSIGNMENT 7")
    print("=" * 60)
    
    while True:
        print("\nChoose problem to run:")
        print("1. Coin Change (Greedy Algorithm)")
        print("2. Activity Selection")
        print("3. Shortest Job First Scheduling")
        print("4. Run All Problems")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == '1':
            greedy_coin_change()
        elif choice == '2':
            activity_selection()
        elif choice == '3':
            sjf_scheduling()
        elif choice == '4':
            print("\n" + "=" * 60)
            print("RUNNING ALL PROBLEMS")
            print("=" * 60)
            greedy_coin_change()
            activity_selection()
            sjf_scheduling()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-5.")
        
        if choice != '5':
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()