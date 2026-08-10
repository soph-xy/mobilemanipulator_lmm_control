# User Interface
This is a user interface running on WebSocket for a DJI Robomaster EP chassis and a two-link arm run by Xiaomi Cybergear motors, with an onboard computer (e.g. Jetson Nano, Raspberry Pi).  
### Requirements  
* Python 3.9+  
* Python packages:  
```
pip install websockets python-can robomaster
```
* A CAN driver on the onboard computer

## Preparing the code
Download  `robot_control_server.py`, `robot_control_tabs3.html`, and `index.html` to the onboard computer for the robot, as well as `pcan_cybergear.py` if not downloaded already. Remember to change the URL in `index` to the name of the `robot_control_tabs3` file, especially if it was renamed.  
<br>
If there is a specific CSV sequence you want to run, customize the `run_sequence` function as needed, and change the file name called in `csv_path`.  

#### Writing a CSV file
If the goal is to write a CSV file, run the `csv_writer.py` file. Change the `angletop` and `anglebot` values, as well as the writing function as needed.

## Running the code
On the onboard computer, in a Terminal window opened from the repo directory, run:  
```  
python3 robot_control_server.py
```  
and  
```  
python3 -m http.server 8000
```
in another Terminal window or tab on the same repository. The 8000 can be substituted out for a number of your choice.  

You should see
```
Server listening on ws://0.0.0.0:8765
Open index.html on this computer, a tablet, or a phone on the same WiFi.
```
on the first window, and
```
Serving HTTP on :: port 8000 (http://[::]:8000/) ...
```
on the second. The number after "port" should match whichever one was ran in the `http.server` command.  
<br>
On the device with which you want to control the robot, connect to the same Wi-Fi network. Open a tab with the URL `(http://[::]:8000/)`, with the `[::]` replaced by the IP address of the robot. Once the UI appears, replace the string of numbers after `ws://` along the top with that same IP address, followed by `:8765`.  
Finally, press the blue `Connect` button.

