#AUTHOR: Whoever wrote the template, Tomoki
#DATE: 12/24/2026

#import libraries
import time
import board
from adafruit_lsm6ds.lsm6dsox import LSM6DSOX as LSM6DS
from adafruit_lis3mdl import LIS3MDL
from git import Repo
from picamera2 import Picamera2

#VARIABLES
THRESHOLD = 3     #m/s^2
REPO_PATH = "/Users/tomoki/Documents/Git/team-tino-bwsi-cubesat-2627"
FOLDER_PATH = "/flatsat/images"

#imu and camera initialization
i2c = board.I2C()
accel_gyro = LSM6DS(i2c)
mag = LIS3MDL(i2c, address=0x1E)
picam2 = Picamera2()


def git_push():
    """
    This function is complete. Stages, commits, and pushes new images to your GitHub repo.
    """
    try:
        repo = Repo(REPO_PATH)
        origin = repo.remote('origin')
        print('added remote')
        origin.pull()
        print('pulled changes')
        repo.git.add(REPO_PATH + FOLDER_PATH)
        repo.index.commit('New Photo')
        print('made the commit')
        origin.push()
        print('pushed changes')
    except:
        print('Couldn\'t upload to git')


def img_gen(name):
    """
    This function is complete. Generates a new image name.

    Parameters:
        name (str): your name ex. MasonM
    """
    t = time.strftime("_%H%M%S")
    imgname = (f'{REPO_PATH}/{FOLDER_PATH}/{name}{t}.jpg')
    return imgname


def take_photo():
    while True:
        accelx, accely, accelz = accel_gyro.acceleration

        #when at rest, the acceleration in the x/y direction is 0, and the acceleration in the z direction is the acceleration due to gravity, g (= 9.81m/s^2)
        if(abs(accelx) > THRESHOLD or abs(accely) > THRESHOLD or (abs(accelz)) - 9.81 > THRESHOLD):
            time.sleep(5)
            name = "TomokiT"
            picam2.start_and_capture_file(img_gen(name))
            git_push()

        time.sleep(0.1)

def main():
    take_photo()


if __name__ == '__main__':
    main()