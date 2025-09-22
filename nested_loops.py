outer_counter = 0
inner_counter = 0
while outer_counter <= 3:
    print("Outer Loop Count", outer_counter)
    while inner_counter <= 2:
        print("Inner Loop Count", inner_counter)
        inner_counter = inner_counter + 1
    outer_counter = outer_counter + 1