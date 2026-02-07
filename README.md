# smart_waste_segregator
Smart Waste Segregator is an Arduino-based automated system that classifies waste into metal, wet, and dry using sensors and motor-driven mechanisms. It reduces manual effort, improves hygiene, and supports efficient and sustainable waste management.
 Smart Waste Segregator

The Smart Waste Segregator is an automated waste management system designed to classify and segregate waste into Metal, Wet, and Dry categories using sensor-based detection and embedded system control. The project aims to reduce manual effort, improve hygiene, and enhance recycling efficiency by performing segregation at the source.

The system is built around an Arduino Uno microcontroller and integrates an IR sensor for object detection, an inductive proximity sensor for metal identification, and a moisture (raindrop) sensor to differentiate wet and dry waste. Based on sensor inputs, the controller activates a servo motor to regulate waste entry and a stepper motor (with ULN2003 driver) to direct waste into the appropriate bin.

To improve classification reliability, especially between wet and dry waste, a lightweight machine learning model (Random Forest) is trained offline using sensor data. The learned decision logic is embedded into the system to enhance accuracy while keeping the hardware cost low.

 Key Features

Automatic segregation of Metal, Wet, and Dry waste

Sensor-based real-time detection

Arduino-controlled mechanical sorting mechanism

Servo-controlled inlet flap and stepper-based bin selection

Machine learning–assisted classification (offline training)

Low-cost, modular, and scalable design

 Technologies Used

Hardware: Arduino Uno, IR Sensor, Inductive Proximity Sensor, Moisture Sensor, Servo Motor, Stepper Motor, ULN2003 Driver

Software: Arduino IDE (C/C++), Python (for ML training)

ML Algorithm: Random Forest (offline training)

 Applications

Household waste management

Educational and institutional campuses

Smart city waste segregation systems

This project demonstrates how embedded systems, sensors, and machine learning can be combined to build an efficient and sustainable smart waste management solution.
