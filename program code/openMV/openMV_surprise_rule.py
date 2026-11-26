import sensor, image, time, math
from pupremote import PUPRemoteSensor, OPENMV
p=PUPRemoteSensor(power=True)
p.add_channel('blob', to_hub_fmt='hhhhhh')#h一つで整数一個を送るという意味。この場合7つ。
#現在の値はオレンジ
thresholds = [ (0, 100, 40, 127, 9, 127) ]#赤
thresholds2 = [ (0, 88, -128, -28, -128, 127) ]#緑
#色はLABで(Lmin,Lmax,Amin,Amax,Bmin,Bmax)の形式で指定
sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)
sensor.set_vflip(True)
sensor.set_hmirror(True)
sensor.skip_frames(time = 2000)
sensor.set_auto_gain(False,gain_db= 15 )#光に対する明るさを調整
sensor.set_auto_whitebal(False,rgb_gain_db= (62.1102, 60.206, 64.7559) )
sensor.set_auto_exposure(False,exposure_us= 21450 )#光を調整
print(sensor.get_exposure_us(),sensor.get_rgb_gain_db(),sensor.get_gain_db())
clock = time.clock()
while(True):
    clock.tick()
    img = sensor.snapshot()
    largest_red_blob = []
    largest_red_blob_size = 0
    x=0
    y=0
    height=0
    w=0
    pixels=0
    p_x=0
    p_y=0
    p_height=0
    p_w=0
    p_pixels=0
    largest_green_blob = []
    largest_green_blob_size = 0
    for blob in img.find_blobs(thresholds, pixels_threshold=100, area_threshold=100, merge=True):#赤
        img.draw_rectangle(blob.rect(),color=(255,0,0),thickness=1)
        img.draw_cross(blob.cx(), blob.cy(),color=(255,0,0),thickness=1)
        if blob.pixels() > largest_red_blob_size:
            largest_red_blob_size = blob.pixels()
            y=blob.h()
            w=blob.w()
            height=int(5*y/w)
            largest_red_blob = [blob.cx(),height,blob.pixels()]
            x,height,pixels=largest_red_blob
            print(largest_red_blob)
    for blob in img.find_blobs(thresholds2, pixels_threshold=100, area_threshold=100, merge=True):#緑
        img.draw_rectangle(blob.rect(),color=(0,255,0),thickness=1)
        img.draw_cross(blob.cx(), blob.cy(),color=(0,255,0),thickness=1)
        if blob.pixels() > largest_green_blob_size:
            largest_green_blob_size = blob.pixels()
            p_y=blob.h()
            p_w=blob.w()
            p_height=int(5*p_y/p_w)
            largest_green_blob = [blob.cx(),p_height,blob.pixels()]
            p_x,p_height,p_pixels=largest_green_blob
            print(largest_green_blob)
    print(x,height,pixels,p_x,p_height,p_pixels)
    p.update_channel('blob',x,height,pixels,p_x,p_height,p_pixels)
    state=p.process()
