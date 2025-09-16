import rclpy
import math 
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        #Timer setup 
        self.timer_period = 0.01  #A smaller value will produce more accurate shapes. 
        self.timer = self.create_timer(self.timer_period, self.timer_callback)
        self.time = 0.0 #Time elapsed for the current aciton(moving straight or turning). 
        self.goal_time = 0.0 #Used to keep track of the time needed before the turtle switches between 
        #turning and moving straight and vice-versa.  
        #Velocity setup
        self.linear_x = 1.0
        self.angular_z = 0.5 #Turning speed 
        #Angles and their associated times. Note that angle 1 and angle 2 must add to 180 degrees. 
        angle_1 = 30 * (math.pi / 180) 
        angle_2 = 150 * (math.pi / 180) 
        self.angle_1_time = (angle_1) / self.angular_z #Time needed to turn for angle 1. 
        self.angle_2_time = (angle_2) / self.angular_z #Time needed to turn for angle 2. 
        #Diamond Setup. 
        self.side_length = 4 #Length of the diamond sides. 
        self.side_time = self.side_length / self.linear_x #Time needed to draw the diamond length. 
        self.should_turn = True #Keeps track of whether the turtle should be turning or not. 
        self.lengths_drawn = 0 #Keeps track of how many lengths have been draw. 
    
    def timer_callback(self):
        msg = Twist() 
        self.time += self.timer_period

        #Stops the turtle once all sides have been drawn. 
        if self.lengths_drawn >= 4: 
            msg.linear.x = 0.0 
            msg.angular.z = 0.0 
            self.time = 0 
            self.goal_time = 0 
            print("Finished Drawing Diamond!") 
        else: 
            #Actions for the turtle moving straight. 
            if not self.should_turn: 
                msg.linear.x = self.linear_x 
                msg.angular.z = 0.0
                self.goal_time = self.side_time 
                #If the turtle has completed the edge 
                if self.time > self.goal_time: 
                    self.should_turn = True 
                    self.lengths_drawn = self.lengths_drawn + 1 
                    self.time = 0 
            #Actions for the turtle turning. 
            else: 
                msg.linear.x = 0.0 
                msg.angular.z = self.angular_z 
                #To create a diamond we must switch the turning angle everytime we draw an edge. 
                if self.lengths_drawn % 2 == 0: 
                    self.goal_time = self.angle_1_time
                else: 
                    self.goal_time = self.angle_2_time 
                #If the turtle has completed turning. 
                if self.time > self.goal_time: 
                    self.should_turn = False 
                    self.time = 0 
            print("time: {} goal_time: {}".format(self.time, self.goal_time))
        self.publisher.publish(msg) 

def main(args=None):
    rclpy.init(args=args)

    turtle_controller = TurtleController()

    rclpy.spin(turtle_controller)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    turtle_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
