import gxipy as gx
import cv2
import tkinter as tk
from PIL import Image, ImageTk
import os
import time
import numpy as np

# Dossier de sauvegarde
save_folder = r"C:/Users/Think/Desktop/IM"
os.makedirs(save_folder, exist_ok=True)

# Initialisation Device Manager
device_manager = gx.DeviceManager()
dev_num, dev_info_list = device_manager.update_device_list()
if dev_num < 3:
    print(f"Seulement {dev_num} cam détectée. Il faut au moins 3 caméras.")
    exit()

# Ouverture sécurisée des 3 caméras
cams = []
for i in range(3):
    try:
        cam = device_manager.open_device_by_index(i + 1)
        cam.TriggerMode.set(gx.GxSwitchEntry.ON)
        cam.TriggerSource.set(gx.GxTriggerSourceEntry.LINE0)
        cam.ExposureTime.set(20000)
        cam.Gain.set(5.0)
        cam.stream_on()
        cams.append(cam)
        print(f"Caméra {i+1} ouverte avec succès.")
    except Exception as e:
        print(f"Impossible d’ouvrir caméra {i+1} : {e}")

# Vérifier qu'on a bien 3 caméras
if len(cams) < 3:
    print("Impossible d'ouvrir 3 caméras. Vérifiez les connexions.")
    exit()


def get_frame(cam, timeout=500):
    try:
        frame = cam.data_stream[0].get_image(timeout=timeout)
        if frame is not None and frame.get_status() == 0:
            return frame.get_numpy_array()  
    except Exception as e:
        print(f"Erreur caméra: {e}")
    return None


class CameraApp:
    def __init__(self, root, cams):
        self.root = root
        self.cams = cams
        self.labels = []

        
        self.blank_image = np.zeros((240, 320, 3), dtype=np.uint8)
        img = Image.fromarray(self.blank_image)
        imgtk = ImageTk.PhotoImage(img)

        
        for i in range(3):
            lbl = tk.Label(root, image=imgtk)
            lbl.imgtk = imgtk
            lbl.pack(side="left", padx=5, pady=5)
            self.labels.append(lbl)

        self.update_loop()

    def update_loop(self):
        for i, cam in enumerate(self.cams):
            img_gray = get_frame(cam, timeout=5000)
            if img_gray is not None:
                img_bgr = cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)
                img_resized = cv2.resize(img_bgr, (320, 240))

                img_pil = Image.fromarray(img_resized)
                imgtk = ImageTk.PhotoImage(image=img_pil)
                self.labels[i].configure(image=imgtk)
                self.labels[i].imgtk = imgtk

                # Sauvegarde automatique
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = os.path.join(save_folder, f"cam{i+1}_{timestamp}.jpg")
                cv2.imwrite(filename, img_gray)
            else:
                # Affiche un flux noir si pas d'image
                img_pil = Image.fromarray(self.blank_image)
                imgtk = ImageTk.PhotoImage(img_pil)
                self.labels[i].configure(image=imgtk)
                self.labels[i].imgtk = imgtk

        self.root.after(500, self.update_loop)

root = tk.Tk()
root.title("Capture Trigger 3 Caméras")
app = CameraApp(root, cams)
root.mainloop()


for cam in cams:
    cam.stream_off()
    cam.close_device()
