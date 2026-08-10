import csv
from collections import defaultdict
import math
import time

import can
from pcan_cybergear import CANMotorController

import robomaster
from robomaster import robot

import os
'''
ep_robot = robot.Robot()
ep_robot.initialize(conn_type='sta')
ep_chassis = ep_robot.chassis
'''

bus = can.Bus(
    interface="pcan",
    channel="PCAN_USBBUS1",
    bitrate=1000000,
)

elbow = CANMotorController(bus, motor_id=102, main_can_id=254)
shoulder = CANMotorController(bus, motor_id=101, main_can_id=254)

elbow.enable()
shoulder.enable()
elbow.set_0_pos()
shoulder.set_0_pos()

#KP1=0.291
#KD1=0.0727
#KP2=0.133
#KD2=0.0333
KP1=19.42
KD1=.97
KP2=16
KD2=0.8
G1=0
G2=0

angletop = 2.613679713130388
anglebot = 1.09159227893492
chassis_x = 0.0

m1 = 0.2
m2 = 0.3
q1=0
q2=0

xb_s = 0
th1d_s = 0
th2d_s = 0
g=9.8
l1=.28
lc2=.115
lc1=.21

'''
def function(xb_s,th1_s,th2_s,xbd_s,th1d_s,th2d_s,m0,m1,m2,l1,l2,lc1,lc2,I1,I2,g):
     [g*lc2.*m2.*cos(th1_s+th2_s)+lc2.*m2.*xb_s.*sin(th1_s+th2_s)+g.*l1.*m2.*cos(th1_s)+g.*lc1.*m1.*cos(th1_s)+l1.*m2.*xb_s.*sin(th1_s)+lc1.*m1.*xb_s.*sin(th1_s); ]
     [lc2.*m2.*(g.*cos(th1_s+th2_s)+xb_s.*sin(th1_s+th2_s)+l1.*sin(th2_s))]
'''

def position_handler(position):
    global chassis_x
    x, __, __ = position

    chassis_x = x
    #chassis_y = y
#ep_chassis.sub_position(freq=10, callback=position_handler)

main_dict = defaultdict(list)

with open('test.csv', mode='w',newline='') as csvfile:
    writer = csv.writer(csvfile, delimiter=',')
    writer.writerow(["time","q1","q2","torque1","torque2","x",])
    start_time = time.time()

    while time.time() - start_time < 10:
        topresult = elbow.send_motor_control_command(torque=lc2*m2*(g*math.cos(q2+q1)+xb_s*math.sin(q2+q1)+l1*math.sin(q1)), target_angle=angletop, target_velocity=0, Kp=KP2, Kd=KD2)
        botresult = shoulder.send_motor_control_command(torque=g*lc2*m2*math.cos(q2+q1)+lc2*m2*xb_s*math.sin(q2+q1)+g*l1*m2*math.cos(q2)+g*lc1*m1*math.cos(q2)+l1*m2*xb_s*math.sin(q2)+lc1*m1*xb_s*math.sin(q2), target_angle=anglebot, target_velocity=0, Kp=KP1, Kd=KD1)

        q2 = math.degrees(topresult[2])
        q1 = math.degrees(botresult[2])
        torque2=topresult[1]
        torque1=botresult[1]

        writer.writerow([round(time.time() - start_time,2),round(float(q1),2),round(float(q2),2),round(float(torque1),2),round(float(torque2),2),round(float(chassis_x),2)])
        csvfile.flush()
        time.sleep(.157)

elbow.disable()
shoulder.disable()
bus.shutdown()
#ep_chassis.drive_speed(x=0, y=0, z=0)
#ep_robot.close()