

""" Implementing a Discrete Bayes Filter on a 20 cell array.
     Motion model focused implementation """

def bayes_filter(old_belif_world, temp_world, direction):
     
     """ Computes the new belif for each cell in the world array. 
         Based on the action taken by the robot. """
    
     for i in range(len(old_belif_world)):
        if direction == "forward":

            if i == len(old_belif_world) - 1: # at the right boundary 100% probability stay
                new_belif = old_belif_world[i] * 1
                temp_world[i] = new_belif
                
            elif i == len(old_belif_world) - 2: # located at the second to last cell
                new_belif = (old_belif_world[i-2] * 0.25) + (old_belif_world[i-1] * 0.5) + (old_belif_world[i] * 0.25) 
                temp_world[i] = new_belif

            elif i == 0: # at the left boundary 100% probability stay
                new_belif = old_belif_world[i] * 1
                temp_world[i] = new_belif

            elif i == 1: # located at the second to last cell
                new_belif =  (old_belif_world[i-2] * 0.25) + (old_belif_world[i-1] * 0.5) + (old_belif_world[i] * 0.25)
                temp_world[i] = new_belif
            else: 
                new_belif = (old_belif_world[i-2] * 0.25) + (old_belif_world[i-1] * 0.5) + (old_belif_world[i] * 0.25) 
                temp_world[i] = new_belif

        elif direction == "backward":

            if i == len(old_belif_world) - 1: # at the right boundary 100% probability stay
                new_belif = old_belif_world[i] * 1
                temp_world[i] = new_belif

            elif i == len(old_belif_world) - 2: # located at the second to last cell
                new_belif = (old_belif_world[i+1] * 0.75) + (old_belif_world[i] * 0.25) 
                temp_world[i] = new_belif
            
            elif i == 0: # at the left boundary 100% probability stay
                new_belif = old_belif_world[i] * 1
                temp_world[i] = new_belif

            elif i == 1: # located at the second to last cell
                new_belif =  (old_belif_world[i+2] * 0.25) + (old_belif_world[i+1] * 0.5) + (old_belif_world[i] * 0.25)
                temp_world[i] = new_belif

            else: 
               new_belif = (old_belif_world[i+2] * 0.25) + (old_belif_world[i+1] * 0.5) + (old_belif_world[i] * 0.25) 
               temp_world[i] = new_belif

     # Normalising step 
     total = sum(temp_world)
     temp_world = [cell / total for cell in temp_world]
               
     return temp_world


def main():
    world = [0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0]
    temp_world = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0] # to hold new beifs and copy them into world after calculations
    actions = ["forward","forward","forward","forward",
              "forward","forward","forward","forward",
              "forward","forward","backward","backward",
              "backward","backward","backward"]
    
    robot_pos = 10 # initialised at position 10
    for action_index, action in enumerate(actions):

        # Track where the robot position
        if action == "forward":
            robot_pos += 1
        elif action == "backward":
            robot_pos -= 1

        temp_world = bayes_filter(world, temp_world,action)
        world = temp_world

        #if action_index == 0: # uncomment this to see output world after one action
        print([ f"{cell:.3f}" for cell in world])
        print(f"Current Action: {action}")
        print(f"Robot True Position: {robot_pos}")
        max_belif = max(world)
        print(f"Max probability: {max_belif:.3f}")
        print(f"Robot Likely Position: {world.index(max_belif)}")
        total_probability = sum(world)
        print(f"Total Probability: {total_probability} \n")


if __name__ == '__main__':
    main()