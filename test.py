import sys

sys.stdin = open("socdist1.in", "r")
sys.stdout = open("socdist1.out", "w")


N_str = sys.stdin.readline().strip()
if not N_str:
    sys.exit(0)
N = int(N_str)
barn = sys.stdin.readline().strip()

cow_positions = []
for i in range(N):
    if barn[i] == '1':
        cow_positions.append(i)


if len(cow_positions) == 0:
    print(N - 1)
else:

    min_orig_d = float('inf')
    for i in range(0, len(cow_positions) - 1):
        min_orig_d = min(min_orig_d, cow_positions[i+1] - cow_positions[i])

    left_edge = cow_positions[0]
    right_edge = (N - 1) - cow_positions[-1]


    interior_gaps = []
    for i in range(0, len(cow_positions) - 1):
        interior_gaps.append(cow_positions[i+1] - cow_positions[i])
    interior_gaps.sort(reverse=True)

    s1 = 0
    s2 = 0
    s3 = 0
    
    if len(interior_gaps) >= 1:
        s1 = interior_gaps[0] // 3

        best_edge = max(left_edge, right_edge)
        s3 = min(best_edge, interior_gaps[0] // 2)

    if len(interior_gaps) >= 2:

        s2 = min(interior_gaps[0] // 2, interior_gaps[1] // 2)

    s4 = min(left_edge, right_edge)

    s5 = left_edge // 2
    s6 = right_edge // 2

    best_new_placement = max(s1, s2, s3, s4, s5, s6)

    final_answer = min(best_new_placement, min_orig_d)

    print(final_answer)