#緑は左、赤は右
#payload[2]は赤のpixel数,payload[5]は緑のpixel数
#payload[0]は赤のx座標,payload[1]は赤のy座標
#payload[3]は緑のx座標,payload[4]は緑のy座標
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pupremote_hub import PUPRemoteHub
from pybricks.pupdevices import Motor,ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.hubs import PrimeHub
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from micropython import const#定数
hub = PrimeHub()
p=PUPRemoteHub(Port.F)
p.add_channel('blob','hhhhhh')
back_motor=Motor(Port.C)
front_motor=Motor(Port.D)
eyes=UltrasonicSensor(Port.E)
left_sensor=UltrasonicSensor(Port.A)
right_sensor=UltrasonicSensor(Port.B)
timer=StopWatch()
voltage = hub.battery.voltage()/1000  # ボルト(V)で取得.7.4ｖで充電
current = hub.battery.current()/1000  # アンペア(A)で取得
print("バッテリー電圧:", voltage, "V")
print("バッテリー電流:", current, "A")
payload=p.call('blob')
distance=0
turn_count=0
one_set_count=0
obstacle=0
color=0
turn_count=0
red_or_green=0
def start_right():
    red=0
    red_or_green=0
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,35)
        back_motor.run(800)
        if Yaw>25:
            back_motor.stop()
            break
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,-35)
        back_motor.run(-500)
        if Yaw>45:
            back_motor.stop()
            break
    wait(300)
    front_motor.run_target(1000,0)
    payload=p.call('blob')
    print(payload)
    if payload[1]>0:
        red=payload[2]/payload[1]
    if payload[1]>6 and payload[1]<11 and red>40:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run((90-Yaw)*15+100)
            if Yaw>90:
                break
        while True:
            front_motor.run_target(1000,0)
            back_motor.run(eyes.distance())
            if eyes.distance()<350:
                break
    else:
        red_or_green=2
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run((70-Yaw)*15+100)
            if Yaw>70:
                back_motor.stop()
                break
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,-35)
        if Yaw>50:
            Yaw=70
        back_motor.run((10-Yaw)*-15+100)
        if Yaw<10:
            back_motor.stop()
            break
    if  red_or_green==1:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(Yaw*15+100)
            if Yaw<0:
                back_motor.stop()
                hub.imu.reset_heading(Yaw)
                break
    if red_or_green==2:
        front_motor.run_target(1000,0)
        back_motor.run_angle(1000,-700)
        wait(100)
        payload=p.call('blob')
        print(payload)
        if payload[1]>0:
            red=payload[2]/payload[1]
        if payload[1]>6 and payload[1]<11 and red>40:
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,35)
                if Yaw<60:
                    Yaw=0
                back_motor.run((90-Yaw)*15+100)
                if Yaw>90:
                    break
            while True:
                front_motor.run_target(1000,0)
                back_motor.run(eyes.distance())
                if eyes.distance()<300:
                    back_motor.stop()
                    break
            while True:
                front_motor.run_target(1000,0)
                back_motor.run(-600)
                if eyes.distance()>350:
                    print("前:",eyes.distance())
                    back_motor.stop()
                    break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(Yaw*15+100)
            if Yaw<0:
                back_motor.stop()
                hub.imu.reset_heading(Yaw)
                break
def start_left():
    red_or_green=0
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,-35)
        back_motor.run(1000)
        if Yaw<-25:
            back_motor.stop()
            break
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,35)
        back_motor.run(-1000)
        if Yaw<-45:
            back_motor.stop()
            break
    wait(300)
    front_motor.run_target(1000,0)
    payload=p.call('blob')
    print(payload)
    if payload[1]>0:
        red=payload[2]/payload[1]
    if payload[1]>5 and payload[1]<10 and red>40:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run((90+Yaw)*15+100)
            if Yaw<-90:
                break
        while True:
            front_motor.run_target(1000,0)
            back_motor.run(eyes.distance())
            if eyes.distance()<350:
                break
    else:
        red_or_green=2
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run((70+Yaw)*15+100)
            if Yaw<-70:
                back_motor.stop()
                break
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,35)
        back_motor.run(Yaw*-15-100)
        if Yaw<0:
            back_motor.stop()
            break
def surprised_green():
    print("surprised_green")
    payload=p.call('blob')
    print("payload:",payload)
    target=3000*payload[4]/10
    print("target:",target)
    if payload[5]>target:
        print("近い")
        while True:
            payload=p.call('blob')
            hub.light.on(Color.RED)
            front_motor.run_target(1000,0)
            back_motor.run(-1000)
            if payload[5]<target:
                back_motor.stop()
                break
    while True:#赤回避
        payload=p.call('blob')
        print(payload)
        hub.light.on(Color.RED)
        direction=(payload[3]-160)*0.15#P制御
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)
        back_motor.run(1000)
        if payload[5]>20000 or payload[5]<0:
            front_motor.run_target(1000,0)
            back_motor.run(-200)
        if payload[5]>=target:#赤に近づいた
            timer.reset()
            front_motor.run_target(1000,35)
            while True:#右
                hub.light.off()
                front_motor.run_target(1000,35)
                back_motor.run(1000) 
                if timer.time()>600:
                    front_motor.run_target(1000,-35)
                    break
            while True:#yaw<10まで左に曲がる途中でコーナーセクション読み取り
                payload=p.call('blob')
                print(payload)
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,-35)
                if Yaw>30:
                    Yaw=70
                back_motor.run((Yaw-10)*15+100)
                if payload[2]>200:
                    global red_or_green
                    hub.light.on(Color.RED)
                    red_or_green=1
                elif payload[5]>200:
                    global red_or_green
                    hub.light.on(Color.GREEN)
                    red_or_green=2
                if Yaw<10:
                    break
            Yaw=hub.imu.heading()
            payload=p.call('blob')
            if Yaw<0:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    back_motor.run(100)
                    front_motor.run_target(1000,35)
                    if Yaw>0:
                        back_motor.stop()
                        break
            else:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    front_motor.run_target(1000,-35)
                    back_motor.run(200)
                    if Yaw<0:
                        back_motor.stop()
                        break
            break
def surprised_red():
    print("surprised_red")
    payload=p.call('blob')
    print("payload:",payload)
    target=3000*payload[1]/10
    print("target:",target)
    if payload[2]>target:
        print("近い")
        while True:
            payload=p.call('blob')
            hub.light.on(Color.GREEN)
            front_motor.run_target(1000,0)
            back_motor.run(-1000)
            if payload[2]<target:
                back_motor.stop()
                break
    while True:#緑回避
        payload=p.call('blob')
        print(payload)
        hub.light.on(Color.GREEN)
        direction=(payload[0]-160)*0.15#P制御
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)
        back_motor.run(1000) 
        if payload[2]>20000 or payload[2]<0:
                front_motor.run_target(1000,0)
                back_motor.run(-200)
        if payload[2]>=target:#緑に近づいた
            timer.reset()
            front_motor.run_target(1000,-35)
            while True:#左
                hub.light.off()
                front_motor.run_target(1000,-35)
                back_motor.run(1000) 
                if timer.time()>500:
                    front_motor.run_target(1000,35)
                    break
            while True:#yaw>-10まで右に曲がる。途中読み取り
                Yaw=hub.imu.heading()
                payload=p.call('blob')
                print(payload)
                front_motor.run_target(1000,35)
                if Yaw<-30:
                    Yaw=-70
                back_motor.run((Yaw+10)*-15+100)
                if payload[2]>200:
                    global red_or_green
                    hub.light.on(Color.RED)
                    red_or_green=1
                elif payload[5]>200:
                    global red_or_green
                    hub.light.on(Color.GREEN)
                    red_or_green=2
                if Yaw>-10:
                    break
            Yaw=hub.imu.heading()
            if Yaw<0:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    back_motor.run(100)
                    front_motor.run_target(1000,35)
                    if Yaw>0:
                        back_motor.stop()
                        break
            else:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    front_motor.run_target(1000,-35)
                    back_motor.run(200)
                    if Yaw<0:
                        back_motor.stop()
                        break
            break 
def normal_green():
    print("normal_green")
    payload=p.call('blob')
    print("payload:",payload)
    if payload[5]>3000:
        print("近い")
        while True:
            payload=p.call('blob')
            hub.light.on(Color.GREEN)
            front_motor.run_target(1000,0)
            back_motor.run(-1000)
            if payload[5]<3000:
                back_motor.stop()
                break
    while True:#緑回避
        payload=p.call('blob')
        print(payload)
        hub.light.on(Color.GREEN)
        direction=(payload[3]-160)*0.15#P制御
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)
        back_motor.run(1000)
        if payload[5]>20000 or payload[5]<0:
                front_motor.run_target(1000,0)
                back_motor.run(-200)
        if payload[5]>=3000:#緑に近づいた
            timer.reset()
            front_motor.run_target(1000,-35)
            while True:#左
                hub.light.off()
                front_motor.run_target(1000,-35)
                back_motor.run(1000) 
                if timer.time()>500:
                    front_motor.run_target(1000,35)
                    break
            while True:#yaw>-10まで右に曲がる。途中読み取り
                Yaw=hub.imu.heading()
                payload=p.call('blob')
                print(payload)
                front_motor.run_target(1000,35)
                if Yaw<-30:
                    Yaw=-70
                back_motor.run((Yaw+10)*-15+100)
                if payload[2]>200:
                    global red_or_green
                    hub.light.on(Color.RED)
                    red_or_green=1
                elif payload[5]>200:
                    global red_or_green
                    hub.light.on(Color.GREEN)
                    red_or_green=2
                if Yaw>-10:
                    break
            Yaw=hub.imu.heading()
            if Yaw<0:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    back_motor.run(100)
                    front_motor.run_target(1000,35)
                    if Yaw>0:
                        back_motor.stop()
                        break
            else:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    front_motor.run_target(1000,-35)
                    back_motor.run(200)
                    if Yaw<0:
                        back_motor.stop()
                        break
            break
def normal_red():
    print("normal_red")
    payload=p.call('blob')
    print("payload:",payload)
    if payload[2]>3000:
        print("近い")
        while True:
            payload=p.call('blob')
            hub.light.on(Color.RED)
            front_motor.run_target(1000,0)
            back_motor.run(-1000)
            if payload[2]<3000:
                back_motor.stop()
                break
    while True:#赤回避
        payload=p.call('blob')
        print(payload)
        hub.light.on(Color.RED)
        direction=(payload[0]-160)*0.15#P制御
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)
        back_motor.run(1000) 
        if payload[2]>20000 or payload[2]<0:
            front_motor.run_target(1000,0)
            back_motor.run(-200)
        if payload[2]>=3000:#赤に近づいた
            timer.reset()
            front_motor.run_target(1000,35)
            while True:#右
                hub.light.off()
                front_motor.run_target(1000,35)
                back_motor.run(1000) 
                if timer.time()>600:
                    front_motor.run_target(1000,-35)
                    break
            while True:#yaw<10まで左に曲がる途中でコーナーセクション読み取り
                payload=p.call('blob')
                print(payload)
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,-35)
                if Yaw>30:
                    Yaw=70
                back_motor.run((Yaw-10)*15+100)
                if payload[2]>200:
                    global red_or_green
                    hub.light.on(Color.RED)
                    print(payload)
                    red_or_green=1
                elif payload[5]>200:
                    global red_or_green
                    hub.light.on(Color.GREEN)
                    print(payload)
                    red_or_green=2
                if Yaw<10:
                    back_motor.stop()
                    wait(100)
                    break
            Yaw=hub.imu.heading()
            if Yaw<0:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    back_motor.run(-200)
                    front_motor.run_target(1000,-35)
                    if Yaw>0:
                        back_motor.stop()
                        break
            else:
                while True:
                    Yaw=hub.imu.heading()
                    payload=p.call('blob')
                    front_motor.run_target(1000,-35)
                    back_motor.run(200)
                    if Yaw<0:
                        back_motor.stop()
                        break
            break
def right():#回りながらオブジェクトを検知するときに検知するピクセル数をサプライズ用に読み取ったら高さからピクセル数を変更するようにする
    global obstacle
    global red_or_green
    print("right_turn")
    obstacle=0
    target=0
    red=0
    green=0
    left_distance=0
    while True:#直進
        hub.light.on(Color.BLUE)
        payload=p.call('blob')
        Yaw=hub.imu.heading()
        direction=(0-Yaw)*1.3
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)         
        back_motor.run(1000)  
        if payload[2]<10 and payload[5]<10 and eyes.distance()<700:
            back_motor.stop()
            print("Yaw:",Yaw)
            break
    print("前の距離:",eyes.distance())
    print("左の距離:",left_sensor.distance())
    print("turn_count",turn_count)
    if left_sensor.distance()>500:
        left_distance=left_sensor.distance()
        while True:#前25㎝まで前進
            hub.light.on(Color.BLUE)
            Yaw=hub.imu.heading()
            direction=(0-Yaw)*1.3
            front_motor.run_target(1000,direction)
            back_motor.run(1000)
            if eyes.distance()<250:
                hub.light.off()
                print(eyes.distance())
                back_motor.stop()
                break
        payload=p.call('blob')
        while True:
            payload=p.call('blob')
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            if Yaw<70:
                Yaw=40
            back_motor.run((Yaw-90)*15-100)
            if payload[2]>700 or payload[5]>700:
                back_motor.stop()
                wait(100)
                payload=p.call('blob')
            if Yaw>90 or payload[2]>700 or payload[5]>700:
                Yaw=hub.imu.heading()
                hub.imu.reset_heading(Yaw-90)
                back_motor.stop()
                break
        if payload[2]>0:
            red=payload[2]/payload[1]
        if payload[5]>0:
            green=payload[5]/payload[4]
        if (red>60 and red<100) or (green>60 and green<100):
            print("中央")
            obstacle=1
        if red<60 and green<60:
            print("not_found")
            payload=p.call('blob')
    else:
        left_distance=left_sensor.distance()
        while True:
            payload=p.call('blob')
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(1000)
            if payload[2]>700 or payload[5]>700:
                back_motor.stop()
                wait(100)
                payload=p.call('blob')
            if Yaw>45 or payload[2]>700 or payload[5]>700:
                back_motor.stop()
                break
        while True:
            payload=p.call('blob')
            Yaw=hub.imu.heading()
            if payload[2]<700 and payload[5]<700:
                front_motor.run_target(1000,-35)
            if Yaw<70:
                Yaw=40
            back_motor.run((Yaw-90)*15-100)
            if payload[2]>700 or payload[5]>700:
                back_motor.stop()
                wait(100)
                payload=p.call('blob')
            if Yaw>90 or payload[2]>700 or payload[5]>700:
                Yaw=hub.imu.heading()
                hub.imu.reset_heading(Yaw-90)
                back_motor.stop()
                break
        if payload[2]<700 and payload[5]<700:
            print("not_found")
            payload=p.call('blob')
    wait(100)
    payload=p.call('blob')
    print("payload:",payload)
    Yaw=hub.imu.heading()
    print("Yaw:",Yaw)
    if payload[2]>payload[5] and payload[2]>700:
        ("red")
        target=3000*payload[1]/10
        print("target:",target)
        if Yaw<-35:
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,35)
                back_motor.run(1000)
                if Yaw>-25:
                    back_motor.stop()
                    break
            front_motor.run_target(1000,0)
            timer.reset()
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if timer.time()>1500:
                    print(timer.time())
                    back_motor.stop()
                    wait(300)
                    payload=p.call('blob')
                    print("payload:",payload)
                    break
        elif payload[2]>target:
            print("近い")
            while True:
                payload=p.call('blob')
                hub.light.on(Color.YELLOW)
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if payload[2]<target:
                    back_motor.stop()
                    break
        if payload[1]>12 or payload[1]<7:
            surprised_red()
        else:
            normal_red()
    elif payload[5]>payload[2] and payload[5]>700:
        print("green")
        target=6000*payload[4]/10
        print("target:",target)
        if Yaw<-35:
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,35)
                back_motor.run(1000)
                if Yaw>-25:
                    back_motor.stop()
                    break
            front_motor.run_target(1000,0)
            timer.reset()
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if timer.time()>1500:
                    print(timer.time())
                    back_motor.stop()
                    wait(300)
                    payload=p.call('blob')
                    print("payload:",payload)
                    break
        elif payload[5]>target:
            print("近い")
            while True:
                payload=p.call('blob')
                hub.light.on(Color.YELLOW)
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if payload[5]<target:
                    back_motor.stop()
                    break
        if payload[4]>12 or payload[4]<7:
            surprised_green()
        else:
            normal_green()
    else:
        print("not_found")
        front_motor.run_target(1000,0)
        if left_distance>1000:
            left_distance=800
        time=(1000-left_distance)*2.3
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,(0-Yaw)*1.3)
            back_motor.run(1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
        Yaw=hub.imu.heading()
        if Yaw<0:
            while True:
                Yaw=hub.imu.heading()
                payload=p.call('blob')
                back_motor.run(-200)
                front_motor.run_target(1000,-35)
                if Yaw>0:
                    back_motor.stop()
                    break
        else:
            while True:
                Yaw=hub.imu.heading()
                payload=p.call('blob')
                front_motor.run_target(1000,-35)
                back_motor.run(200)
                if Yaw<0:
                    back_motor.stop()
                    break
    timer.reset()
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,(0-Yaw)*1.3)
        back_motor.run(1000)
        if timer.time()>900:
            print(timer.time())
            break
    print("左の距離:",left_sensor.distance())
    print("右の距離:",right_sensor.distance())
    left_distance=left_sensor.distance()
    right_distance=right_sensor.distance()
    payload=p.call('blob')
    print(payload)
    if payload[1]>0:
        red=payload[2]/payload[1]
    if payload[4]>0:
        green=payload[5]/payload[4]
    print("red:",red,"green:",green)
    if red>green and red>40:
        target=500*payload[1]/10
    elif green>red and green>40:
        target=500*payload[4]/10
    print("target:",target)
    back_motor.stop()
    if (left_distance<450 and red<50 and green<50) and turn_count!=11 and obstacle!=1:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw>15 or red>40 or green>40:
                back_motor.stop()
                break
        wait(100)
        payload=p.call('blob')
        print("payload:",payload)
        if payload[1]>0:
            red=payload[2]/payload[1]
        if payload[4]>0:
            green=payload[5]/payload[4]
            print("red:",red,"green:",green)
        if red<40 and green<40:
            obstacle=1
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,35)
                if Yaw>20:
                    Yaw=90
                back_motor.run((0-Yaw)*15-100)
                if Yaw<0:
                    back_motor.stop()
                    break
    elif (right_distance<450 and red<50 and green<50) and turn_count!=11 and obstacle!=1:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw<-15 or red>40 or green>40:
                back_motor.stop()
                break
        wait(100)
        payload=p.call('blob')
        print("payload:",payload)
        if payload[1]>0:
            red=payload[2]/payload[1]
        if payload[4]>0:
            green=payload[5]/payload[4]
        print("red:",red,"green:",green)
        if red<40 and green<40:
            obstacle=1
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,-35)
                if Yaw<-20:
                    Yaw=-90
                back_motor.run(Yaw*15-100)
                if Yaw>0:
                    back_motor.stop()
                    break
    else:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw>15 or red>25 or green>25:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(-1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw<-15 or red>25 or green>25:
                back_motor.stop()
                break
        payload=p.call('blob')
        if payload[1]>0:
            red=payload[2]/payload[1]
        if payload[4]>0:
            green=payload[5]/payload[4]
        print("red:",red,"green:",green)
        if red<25 and green<25:
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,35)
                back_motor.run(1000)
                if Yaw>0:
                    back_motor.stop()
                    break
def left():
    global obstacle
    print("left_turn")
    obstacle=0
    target=0
    red=0
    green=0
    right_distance=0
    while True:#直進
        hub.light.on(Color.BLUE)
        payload=p.call('blob')
        Yaw=hub.imu.heading()
        direction=(0-Yaw)*1.3
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)         
        back_motor.run(1000)  
        if payload[2]<10 and payload[5]<10 and eyes.distance()<700:
            back_motor.stop()
            print("Yaw:",Yaw)
            break
    print("前の距離:",eyes.distance())
    print("左の距離:",right_sensor.distance())
    print("turn_count",turn_count)
    if  right_sensor.distance()>500:
        right_distance=right_sensor.distance()
        while True:#前25㎝まで前進
            hub.light.on(Color.BLUE)
            Yaw=hub.imu.heading()
            direction=(0-Yaw)*1.3
            front_motor.run_target(1000,direction)
            back_motor.run(1000)
            if eyes.distance()<250:
                hub.light.off()
                print(eyes.distance())
                back_motor.stop()
                break
        payload=p.call('blob')
        while True:
            payload=p.call('blob')
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            if Yaw>-70:
                Yaw=-40
            back_motor.run((Yaw+90)*-15-100)
            if payload[2]>700 or payload[5]>700:
                back_motor.stop()
                wait(100)
                payload=p.call('blob')
            if Yaw<-90 or payload[2]>700 or payload[5]>700:
                Yaw=hub.imu.heading()
                hub.imu.reset_heading(Yaw+90)
                back_motor.stop()
                break
        if payload[2]>0:
            red=payload[2]/payload[1]
        if payload[5]>0:
            green=payload[5]/payload[4]
        if (red>60 and red<100) or (green>60 and green<100):
            print("中央")
            obstacle=1
        if red<60 and green<60:
            print("not_found")
            payload=p.call('blob')
    else:
        right_distance=right_sensor.distance()
        while True:
            payload=p.call('blob')
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(1000)
            if payload[2]>700 or payload[5]>700:
                back_motor.stop()
                wait(100)
                payload=p.call('blob')
            if Yaw<-45 or payload[2]>700 or payload[5]>700:
                back_motor.stop()
                break
        while True:
            payload=p.call('blob')
            Yaw=hub.imu.heading()
            if payload[2]<700 and payload[5]<700:
                front_motor.run_target(1000,35)
            if Yaw>-70:
                Yaw=-40
            back_motor.run((Yaw+90)*-15-100)
            if payload[2]>700 or payload[5]>700:
                back_motor.stop()
                wait(100)
                payload=p.call('blob')
            if Yaw<-90 or payload[2]>700 or payload[5]>700:
                Yaw=hub.imu.heading()
                hub.imu.reset_heading(Yaw+90)
                back_motor.stop()
                break
        if payload[2]<700 and payload[5]<700:
            print("not_found")
            payload=p.call('blob')
    wait(100)
    payload=p.call('blob')
    print("payload:",payload)
    Yaw=hub.imu.heading()
    print("Yaw:",Yaw)
    if payload[2]>payload[5] and payload[2]>700:
        target=3000*payload[1]/10
        print("target:",target)
        if Yaw>35:
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,-35)
                back_motor.run(1000)
                if Yaw<25:
                    back_motor.stop()
                    break
            front_motor.run_target(1000,0)
            timer.reset()
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if timer.time()>1500:
                    print(timer.time())
                    back_motor.stop()
                    wait(300)
                    payload=p.call('blob')
                    print("payload:",payload)
                    break
        elif payload[2]>target:
            print("近い")
            while True:
                payload=p.call('blob')
                hub.light.on(Color.YELLOW)
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if payload[2]<target:
                    back_motor.stop()
                    break
        if payload[1]>12 or payload[1]<7:
            surprised_red()
        else:
            normal_red()
    elif payload[5]>payload[2] and payload[5]>700:
        target=6000*payload[4]/10
        print("target:",target)
        if Yaw>35:
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,-35)
                back_motor.run(1000)
                if Yaw<25:
                    back_motor.stop()
                    break
            front_motor.run_target(1000,0)
            timer.reset()
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if timer.time()>1500:
                    print(timer.time())
                    back_motor.stop()
                    wait(300)
                    payload=p.call('blob')
                    print("payload:",payload)
                    break
        elif payload[5]>target:
            print("近い")
            while True:
                payload=p.call('blob')
                hub.light.on(Color.YELLOW)
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if payload[5]<target:
                    back_motor.stop()
                    break
        if payload[4]>12 or payload[4]<7:
            surprised_green()
        else:
            normal_green()
    else:
        front_motor.run_target(1000,0)
        if right_distance==900:
            right_distance=800
        time=(800-right_distance)*3
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,(0-Yaw)*1.3)
            back_motor.run(1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
        Yaw=hub.imu.heading()
        if Yaw<0:
            while True:
                Yaw=hub.imu.heading()
                payload=p.call('blob')
                back_motor.run(200)
                front_motor.run_target(1000,35)
                if Yaw>0:
                    back_motor.stop()
                    break
        else:
            while True:
                Yaw=hub.imu.heading()
                payload=p.call('blob')
                front_motor.run_target(1000,35)
                back_motor.run(-200)
                if Yaw<0:
                    back_motor.stop()
                    break
    timer.reset()
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,(0-Yaw)*1.3)
        back_motor.run(1000)
        if timer.time()>800:
            print(timer.time())
            break
    print("左の距離:",left_sensor.distance())
    print("右の距離:",right_sensor.distance())
    left_distance=left_sensor.distance()
    right_distance=right_sensor.distance()
    payload=p.call('blob')
    print(payload)
    if payload[1]>0:
        red=payload[2]/payload[1]
    if payload[4]>0:
        green=payload[5]/payload[4]
    if red>green and red>40:
        target=500*payload[1]/10
    elif green>red and green>40:
        target=500*payload[4]/10
    back_motor.stop()
    if left_distance<450 and payload[2]<target and payload[5]<target and turn_count!=11 and obstacle!=1:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw>15 or red<25 or green<25:
                back_motor.stop()
                break
        wait(100)
        payload=p.call('blob')
        print("payload:",payload)
        if red<25 and green<25:
            obstacle=1
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,35)
                if Yaw>20:
                    Yaw=90
                back_motor.run((0-Yaw)*15-100)
                if Yaw<0:
                    back_motor.stop()
                    break
    elif right_distance<450 and payload[2]<target and payload[5]<target and turn_count!=11 and obstacle!=1:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw<-15 or red<25 or green<25:
                back_motor.stop()
                break
        wait(100)
        payload=p.call('blob')
        print("payload:",payload)
        if payload[1]>0:
            red=payload[2]/payload[1]
        if payload[4]>0:
            green=payload[5]/payload[4]
            print("red:",red,"green:",green)
        if red<25 and green<25:
            obstacle=1
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,-35)
                if Yaw<-20:
                    Yaw=-90
                back_motor.run(Yaw*15-100)
                if Yaw>0:
                    back_motor.stop()
                    break
    else:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw>15 or red>25 or green>25:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(-1000)
            payload=p.call('blob')
            if payload[1]>0:
                red=payload[2]/payload[1]
            if payload[4]>0:
                green=payload[5]/payload[4]
            print("red:",red,"green:",green)
            if Yaw<-15 or red>25 or green>25:
                back_motor.stop()
                break
        payload=p.call('blob')
        if payload[1]>0:
            red=payload[2]/payload[1]
        if payload[4]>0:
            green=payload[5]/payload[4]
        print("red:",red,"green:",green)
        if red<25 and green<25:
            while True:
                Yaw=hub.imu.heading()
                front_motor.run_target(1000,35)
                back_motor.run(1000)
                if Yaw>0:
                    back_motor.stop()
                    break
def one_set():
    red=0
    green=0
    payload=p.call('blob')
    print("payload:",payload)
    if payload[1]>0:
        red=payload[2]/payload[1]
    if payload[4]>0:
        green=payload[5]/payload[4]
    print("red:",red,"green:",green)
    if red>green and red>50:
        target=3000*payload[1]/10
        print("target:",target)
        if payload[2]>target:
            print("近い")
            while True:
                payload=p.call('blob')
                hub.light.on(Color.YELLOW)
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if payload[2]<target:
                    back_motor.stop()
                    break
        if payload[1]>12 or payload[1]<7:
            surprised_red()
        else:
            normal_red()
    elif green>red and green>50:
        target=3000*payload[4]/10
        print("target:",target)
        if payload[5]>target:
            print("近い")
            while True:
                payload=p.call('blob')
                hub.light.on(Color.YELLOW)
                front_motor.run_target(1000,0)
                back_motor.run(-1000)
                if payload[5]<target:
                    back_motor.stop()
                    break
        if payload[4]>12 or payload[4]<7:
            surprised_green()
        else:
            normal_green()
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,(0-Yaw)*1.3)
        back_motor.run(1000)
        if eyes.distance()<700:
            back_motor.stop()
            break
def last_right():
    print("last_left")
    target=0
    red=0
    green=0
    right_distance=0
    while True:#直進
        hub.light.on(Color.BLUE)
        payload=p.call('blob')
        Yaw=hub.imu.heading()
        direction=(0-Yaw)*1.3
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)         
        back_motor.run(1000)  
        if eyes.distance()<700:
            back_motor.stop()
            print("Yaw:",Yaw)
            break
    print("前の距離:",eyes.distance())
    print("左の距離:",left_sensor.distance())
    print("turn_count",turn_count)
    if  left_sensor.distance()>500:
        left_distance=left_sensor.distance()
        while True:#前25㎝まで前進
            hub.light.on(Color.BLUE)
            Yaw=hub.imu.heading()
            direction=(0-Yaw)*1.3
            front_motor.run_target(1000,direction)
            speed=eyes.distance()+100
            if speed>400:
                speed=1000
            back_motor.run(speed)
            if eyes.distance()<100:
                back_motor.stop()
                hub.light.off()
                print(eyes.distance())
                break
        payload=p.call('blob')
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            if Yaw<40:
                Yaw=-10
            back_motor.run((50-Yaw)*-15-100)
            if Yaw>50:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run((90-Yaw)*25+100)
            if Yaw>90:
                back_motor.stop()
                hub.imu.reset_heading(Yaw-90)
                wait(100)
                payload=p.call('blob')
                break
        print(left_sensor.distance())
        front_motor.run_target(1000,0)
        if left_distance==2000:
            left_distance=1000
        time=(left_distance-100)*2.5
        print("time:",time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
    else:
        left_distance=left_sensor.distance()
        while True:#前25㎝まで前進
            hub.light.on(Color.BLUE)
            Yaw=hub.imu.heading()
            direction=(0-Yaw)*1.3
            front_motor.run_target(1000,direction)
            speed=eyes.distance()+100
            if speed>700:
                speed=1000
            back_motor.run(speed)
            if eyes.distance()<550:
                back_motor.stop()
                hub.light.off()
                print(eyes.distance())
                break
        while True:
            front_motor.run_target(1000,0)
            back_motor.run(-300)
            if eyes.distance()>550:
                back_motor.stop()
                break
        payload=p.call('blob')
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            if Yaw<30:
                Yaw=-10
            back_motor.run((50-Yaw)*15+100)
            if Yaw>50:
                Yaw=hub.imu.heading()
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run((90-Yaw)*-25-100)
            if Yaw>90:
                back_motor.stop()
                hub.imu.reset_heading(Yaw-90)
                wait(100)
                payload=p.call('blob')
                break
        print(left_sensor.distance())
        front_motor.run_target(1000,0)
        time=(left_distance-100)*2.5
        print("time:",time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
    back_motor.stop()
    wait(300)
    payload=p.call('blob')
    if payload[1]>0:
        red=payload[2]/payload[1]
    if payload[4]>0:
        green=payload[5]/payload[4]
    print("payload:",payload)
    print("red:",red,"green:",green)
    print("target:",target)
    if ((payload[4]>12 or payload[4]<7) and red<green and green>50) or (payload[1]<12 and payload[1]>7 and green<red and red>50):
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(1000)
            if Yaw>35:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(Yaw*15+100)
            if Yaw<0:
                back_motor.stop()
                break
        front_motor.run_target(1000,0)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,(0-Yaw)*1.3)
            back_motor.run(1000)
            if timer.time()>2200:
                print(timer.time())
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            if Yaw<50:
                Yaw=10
            back_motor.run((90-Yaw)*-15-100)
            if Yaw>90:
                back_motor.stop()
                break
        hub.imu.reset_heading(Yaw-90)
        front_motor.run_target(1000,0)
        wait(200)
        print("前の距離:",eyes.distance())
        time=(800-eyes.distance())*2.4
        print(time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
    else:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(1000)
            if Yaw<-35:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(Yaw*-15+100)
            if Yaw>0:
                back_motor.stop()
                break
        front_motor.run_target(1000,0)
        back_motor.run_angle(1000,700)
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            if Yaw<50:
                Yaw=10
            back_motor.run((90-Yaw)*15+100)
            if Yaw>90:
                back_motor.stop()
                break
        hub.imu.reset_heading(Yaw-90)
        front_motor.run_target(1000,0)
        wait(200)
        time=(800-eyes.distance())*2.4
        print("前の距離:",eyes.distance())
        print("time:",time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
def last_left():
    print("last_left")
    target=0
    red_or_green=0
    red=0
    green=0
    right_distance=0
    while True:#直進
        hub.light.on(Color.BLUE)
        payload=p.call('blob')
        Yaw=hub.imu.heading()
        direction=(0-Yaw)*1.3
        if direction>=30:
            direction=30
        if direction<=-30:
            direction=-30
        front_motor.run_target(1000,direction)         
        back_motor.run(1000)  
        if eyes.distance()<700:
            back_motor.stop()
            print("Yaw:",Yaw)
            break
    print("前の距離:",eyes.distance())
    print("左の距離:",right_sensor.distance())
    print("turn_count",turn_count)
    if  right_sensor.distance()>500:
        right_distance=right_sensor.distance()
        while True:#前25㎝まで前進
            hub.light.on(Color.BLUE)
            Yaw=hub.imu.heading()
            direction=(0-Yaw)*1.3
            front_motor.run_target(1000,direction)
            speed=eyes.distance()+100
            if speed>400:
                speed=1000
            back_motor.run(speed)
            if eyes.distance()<100:
                back_motor.stop()
                hub.light.off()
                print(eyes.distance())
                break
        payload=p.call('blob')
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            if Yaw>-40:
                Yaw=10
            back_motor.run((50+Yaw)*-15-100)
            if Yaw<-50:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run((90+Yaw)*25+100)
            if Yaw<-90:
                back_motor.stop()
                hub.imu.reset_heading(Yaw+90)
                wait(100)
                payload=p.call('blob')
                break
        print(right_sensor.distance())
        front_motor.run_target(1000,0)
        if right_distance==2000:
            right_distance=500
        time=(right_distance-100)*2.5
        print("time:",time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
    else:
        right_distance=right_sensor.distance()
        while True:#前25㎝まで前進
            hub.light.on(Color.BLUE)
            Yaw=hub.imu.heading()
            direction=(0-Yaw)*1.3
            front_motor.run_target(1000,direction)
            speed=eyes.distance()+100
            if speed>700:
                speed=1000
            back_motor.run(speed)
            if eyes.distance()<550:
                back_motor.stop()
                hub.light.off()
                print(eyes.distance())
                break
        while True:
            front_motor.run_target(1000,0)
            back_motor.run(-300)
            if eyes.distance()>550:
                back_motor.stop()
                break
        payload=p.call('blob')
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            if Yaw>-30:
                Yaw=10
            back_motor.run((50+Yaw)*15+100)
            if Yaw<-50:
                Yaw=hub.imu.heading()
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run((90+Yaw)*-25-100)
            if Yaw<-90:
                back_motor.stop()
                hub.imu.reset_heading(Yaw+90)
                wait(100)
                payload=p.call('blob')
                break
        print(right_sensor.distance())
        front_motor.run_target(1000,0)
        time=(right_distance-100)*2.5
        print("time:",time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
    back_motor.stop()
    wait(300)
    payload=p.call('blob')
    if payload[1]>0:
        red=payload[2]/payload[1]
    if payload[4]>0:
        green=payload[5]/payload[4]
    print("payload:",payload)
    print("red:",red,"green:",green)
    print("target:",target)
    if ((payload[4]>12 or payload[4]<7) and red<green) or (payload[1]<12 and payload[1]>7 and green<red):
        red_or_green=1
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(1000)
            if Yaw<-35:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(Yaw*-15+100)
            if Yaw>0:
                back_motor.stop()
                break
    else:
        red_or_green=2
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            back_motor.run(1000)
            if Yaw>35:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run(Yaw*15+100)
            if Yaw<0:
                back_motor.stop()
                break
    front_motor.run_target(1000,0)
    timer.reset()
    while True:
        front_motor.run_target(1000,(0-Yaw)*1.3)
        back_motor.run(1000)
        if timer.time()>1500:
            back_motor.stop()
            break
    if red_or_green==1:
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            if Yaw>-50:
                Yaw=-10
            back_motor.run((90+Yaw)*15+100)
            if Yaw<-90:
                back_motor.stop()
                break
        hub.imu.reset_heading(Yaw+90)
        front_motor.run_target(1000,0)
        wait(200)
        print("前の距離:",eyes.distance())
        time=(800-eyes.distance())*2.4
        print(time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
    else:
        front_motor.run_target(1000,0)
        timer.reset()
        while True:
            front_motor.run_target(1000,(0-Yaw)*1.3)
            back_motor.run(1000)
            if timer.time()>1000:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,-35)
            back_motor.run((50+Yaw)*-15-100)
            if Yaw<-50:
                back_motor.stop()
                break
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,35)
            if Yaw>-50:
                Yaw=-10
            back_motor.run((90+Yaw)*15+100)
            if Yaw<-90:
                back_motor.stop()
                break
        hub.imu.reset_heading(Yaw+90)
        front_motor.run_target(1000,0)
        wait(200)
        print("前の距離:",eyes.distance())
        time=(800-eyes.distance())*2.4
        print(time)
        timer.reset()
        while True:
            Yaw=hub.imu.heading()
            front_motor.run_target(1000,Yaw*1.3)
            back_motor.run(-1000)
            if timer.time()>time:
                print(timer.time())
                back_motor.stop()
                break
def parking():
    print("parking")
    hub.imu.reset_heading(0)
    front_motor.run_target(1000,-35)
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,-35)
        speed=(Yaw+30)*20+200
        back_motor.run(speed)
        if Yaw<-30:
            back_motor.stop()
            break
    front_motor.run_target(1000,35)
    back_motor.run_angle(500,-700)
    while True:
        Yaw=hub.imu.heading()
        front_motor.run_target(1000,-35)
        back_motor.run(300)
        if Yaw<-90:
            back_motor.stop()
            front_motor.run_target(1000,0)
            break
#_______________________________________________________________________________
hub.imu.reset_heading(0)
while True:
    hub.display.char(str(0))
    if Button.RIGHT in hub.buttons.pressed():
        hub.display.off()
        break
hub.imu.reset_heading(0)
turn_count=0
print(right_sensor.distance())
print(left_sensor.distance())
red_or_green=0
if right_sensor.distance()>left_sensor.distance():
    start_right()
    right()
    right_turn_or_left_turn=1#右回り
else:
    start_left()
    left()
    right_turn_or_left_turn=2#左回り
turn_count=1
while True:
    if turn_count>9:
        hub.display.number(turn_count)
    else:
        hub.display.char(str(turn_count))
    one_set()
    if right_turn_or_left_turn==1:
        right()
    else:
        left()
    turn_count=turn_count+1
    if turn_count==11:
        one_set()
        break
last_right()
parking()
