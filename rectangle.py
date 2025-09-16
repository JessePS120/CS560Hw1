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
        self.turn_time = (math.pi / 2) / self.angular_z #Time needed to turn 90 degrees. 
        #Rectangle setup. This defines the sides of the rectangle. 
        #The sides are drawn in this order: bottom edge, right edge, top edge, left edge. 
        self.rect_lengths = [4, 2] #Length of bottom/top edges then length of right/left edges. 
        self.should_turn = False #Keeps track of whether the turtle should be turning or not. 
        self.which_edge = 0 #Keeps track of which edge is being drawn. 
    
    def timer_callback(self):
        msg = Twist() 
        self.time += self.timer_period

        #Stops the turtle once all sides have been drawn. 
        if self.which_edge >= 4: 
            msg.linear.x = 0.0 
            msg.angular.z = 0.0 
            self.time = 0 
            self.goal_time = 0 
            print("Finished Drawing Rectangle!") 
        else: 
            #Actions for the turtle moving straight. 
            if not self.should_turn: 
                msg.linear.x = self.linear_x 
                msg.angular.z = 0.0
                self.goal_time = self.rect_lengths[self.which_edge % 2] / self.linear_x 
                #If the turtle has completed the edge 
                if self.time > self.goal_time: 
                    self.should_turn = True 
                    self.which_edge = self.which_edge + 1
                    self.time = 0 
            #Actions for the turtle turning. 
            else: 
                msg.linear.x = 0.0 
                msg.angular.z = self.angular_z 
                self.goal_time = self.turn_time 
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
