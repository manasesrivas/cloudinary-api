import cloudinary
import cloudinary.uploader
import cloudinary.api
from cloudinary import CloudinaryImage
from cloudinary import CloudinaryVideo

from dotenv import load_dotenv

load_dotenv()
cloudinary.config(secure=True)

import os
from colorama import Fore, init
init(autoreset=True)
def uplaodFile(file):

    public_id = file.stem
    print(f'{Fore.RESET}[{Fore.LIGHTYELLOW_EX}Esperando respuesta{Fore.RESET}]')
    match file.suffix:
        case ".mp3":
            cloudinary.uploader.upload(file, public_id=public_id, unique_filename = False, overwrite = True, resource_type="video")
            srcURL = CloudinaryVideo(public_id).build_url()
            type_file = "direccion"
        case _:
            cloudinary.uploader.upload(file, public_id=public_id, unique_filename = False, overwrite = True)
            srcURL = CloudinaryImage(public_id).build_url()
            type_file = "poster"


    print(f'\n\n\n[{Fore.CYAN}subido{Fore.RESET}] {Fore.BLUE}{srcURL}{Fore.RESET}')



    with open("canciones_rock.txt", "a") as f:
        f.write(f'\n{public_id}\n{type_file}: {srcURL}')
        print(f'[{Fore.GREEN}Guardado{Fore.RESET}] {file.name}')
    
    os.remove(file)
    print(f'[{Fore.RED}Eliminado{Fore.RESET}] {file.name}\n')




from pathlib import Path


dir = input("Escribe la direccion del archivo -> "+Fore.BLUE).replace('"', "")

direccion = Path(dir)


for file in direccion.iterdir():
    uplaodFile(file)
