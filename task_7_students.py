Number_of_students=52
each_bench_capacity=3
bench_filled=Number_of_students//each_bench_capacity
print(f"{bench_filled} benches are completely filled")
Students_left=Number_of_students%each_bench_capacity
print(f"{Students_left} Student left")
print(f"{(3-Students_left)} students still required to completely fill the bench")
