robot_position = [0, 0]

commands = [
    [1, 0],   # move right
    [0, 1],   # move forward
    [1, 1],   # move diagonally
]

for move in commands:
    robot_position[0] += move[0]
    robot_position[1] += move[1]
    print("Robot moved to:", robot_position)

# Expected Output:
# Robot moved to: [1, 0]
# Robot moved to: [1, 1]    
# Robot moved to: [2, 2]
