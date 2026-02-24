import cv2
import numpy as np

class Robot:
    """
    Robot class
    """
    def __init__(self, index, sim, base_speed=5, proportional_gain=0.1):
        """
        Initialize the robot with its components.
        
        Parameters:
            index (int): Index of the robot.
            sim: CoppeliaSim remote API object.
            base_speed (float): Default speed of the robot's motors.
            proportional_gain (float): Proportional gain for steering angle calculation.
        """
        self.robot_name = f"/PioneerP3DX[{index}]"
        self.left_motor_name = f"{self.robot_name}/leftMotor"
        self.right_motor_name = f"{self.robot_name}/rightMotor"
        self.camera_name = f"{self.robot_name}/Vision_sensor"
        self.base_speed = base_speed  # Default motor speed
        self.proportional_gain = proportional_gain  # Proportional gain for steering
        self.sim = sim
        self.left_motor = None
        self.right_motor = None
        self.camera = None
        self.get_handles()

    def get_handles(self):
        """
        Get handles for robot components.
        
        Todo:
            Implement the function to get handles for various robot components.
        
        Returns:
            None
        """
        self.left_motor = self.sim.getObject(self.left_motor_name)
        self.right_motor = self.sim.getObject(self.right_motor_name)
        self.camera = self.sim.getObject(self.camera_name)

    def get_image(self):
        """
        Get RGB image from the camera, use OpenCV to convert it to grayscale and threshold it, 
        and return the thresholded image.
        
        Todo:
            Implement the function to get image from the camera and threshold it.
        
        Returns:
            thresholded_image (numpy.ndarray): Thresholded image.
        """
        # Get raw image data from simulator
        img_buffer, img_res = self.sim.getVisionSensorImg(self.camera)
        
        # Convert to OpenCV format
        image = np.frombuffer(img_buffer, dtype=np.uint8)
        image = image.reshape((img_res[1], img_res[0], 3))  # Height, Width, Channels
        
        # Convert to grayscale
        gimage = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Apply thresholding
        _, thresh = cv2.threshold(gimage, 1, 255, cv2.THRESH_BINARY)  # Finding the road inside the image

        return thresh

    def handle_camera(self):
        """
        Entry point for the robot to handle the camera. Read the image from the camera, 
        calculate the centroid of the road, and steer the robot accordingly.
        
        Todo:
            Implement the main logic for the robot to handle the camera and steer the robot accordingly.
        
        Returns:
            None
        """
        # Capture the image from the camera
        thresholded = self.get_image()

        # Process the image to find the centroid of the road
        result = self.process_image(thresholded)
    
        # If no road is detected, stop the robot
        if result is None:
            self.stop()
            return
    
        # Unpack the centroid coordinates
        cx, cy = result
          
        # Calculate the steering angle based on the centroid position
        # Calculate the steering angle based on the centroid position
        image_center = thresholded.shape[1] // 2  # Center of the image
        steering = self.calculate_steering_angle(image_center, cx)
      
        self.steer(steering)

    def process_image(self, image):
        """
        Process the image to find the centroid of the road.
        
        Todo:
            Implement the function to find the centroid of the road in the grayscale image.
        
        Returns:
            cx, cy (int, int): Centroid of the road.
        """
        # Find the coordinates of all white pixels (road to be considered in white pixels)
        white_pixels = np.argwhere(image > 0)
      
        # If no road is detected
        if len(white_pixels) == 0:
          return None
      
        # Calculating the centroid by averaging the y and x coordinates separately
        cx = int(np.mean(white_pixels[:, 1])) # Average of the X coordinates
        cy = int(np.mean(white_pixels[:, 0])) # Average of the Y coordinates
        
        return cx, cy
  
    def calculate_steering_angle(self, image_center, road_center):
        """
        Calculate the steering angle based on the deviation of the road centroid from the image center.
        
        Todo:
            Implement the function to calculate the steering angle based on the deviation of the road centroid from the image center.
        
        Parameters:
            image_center (int): Center of the image.
            road_center (int): Centroid of the road.
        
        Returns:
            steering_angle (float): Steering angle.
        """
        if road_center is None:
            return 0.0  # No steering correction if no line is detected
        
        # Calculate deviation and apply proportional control
        deviation = road_center - image_center
        steering_angle = deviation * 0.1  # Proportional gain for steering
        return steering_angle

    def steer(self, steering=0):
        """
        Steer the robot based on the steering angle by adjusting the speed of the left and right motors.
        
        Todo:
            Implement the function to steer the robot.
        
        Parameters:
            steering (float): Steering value.
        
        Returns:
            None
        """
        left_speed = self.base_speed - steering * 1.0  # Subtract steering offset
        right_speed = self.base_speed + steering * 1.0  # Add steering offset
        self.set_wheels_speed(left_speed, right_speed)
    
    def set_wheels_speed(self, left_speed, right_speed):
        """
        Set the speed of the left and right motors of the robot.
        
        Todo:
            Implement the function to set the speed of the left and right motors of the robot by calling the CoppeliaSim remote API.
        
        Parameters:
            left_speed (float): Speed of the left motor.
            right_speed (float): Speed of the right motor.
        
        Returns:
            None
        """
        self.sim.setJointTargetVelocity(self.left_motor, left_speed)
        self.sim.setJointTargetVelocity(self.right_motor, right_speed)

    def stop(self):
        """
        Stop the robot by setting the speed of the left and right motors to zero.
        
        Todo:
            Implement the function to stop the robot by setting the speed of the left and right motors to zero.
        
        Returns:
            None
        """
        self.set_wheels_speed(0, 0)