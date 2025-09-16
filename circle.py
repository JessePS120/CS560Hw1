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
        self.time = 0
        #Velocity setup
        self.linear_x = 0.5
        radius = 2.0 #Radius of the circle. 
        self.angular_z = self.linear_x / radius 
        self.circle_time = (2.0 * math.pi) / self.angular_z #Time needed to create a full circle. 
    
    def timer_callback(self):
        msg = Twist() 
        self.time += self.timer_period
        #Use pre-set velocities unless the circle has been fully drawn. 
        if self.time <= self.circle_time: 
            msg.linear.x = self.linear_x 
            msg.angular.z = self.angular_z 
            print("time: {} circle_time: {}".format(self.time, self.circle_time))
        else: 
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            print("Finished Drawing Circle!") 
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
