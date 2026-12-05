import subprocess
from pathlib import Path

run_folder = Path(r"C:\Program Files\SatDump\bin")
exe = run_folder / "satdump.exe"

pipeline_id = 'noaa_apt' # Satellite ID (lowercase and _ between spaces)
satellite_number = '15'
sample_rate = '11025'
input_file = r"C:\Users\pc\OneDrive\Desktop\Adam\Project Meteor\Sat Dump Inputs\argentina.wav"
output_dir = r"C:\Users\pc\OneDrive\Desktop\Adam\Project Meteor\Sat Dump Outputs\Test"

print('\n--------------------------------------------------')
print(f"Running satump.exe... \n - Input file: {input_file}\n - Output dir: {output_dir}\n - Satellite: {pipeline_id,sample_rate}\n - Sample Rate: {sample_rate}")
print('\n--------------------------------------------------')
print("\n...\n Decoding Images. Please wait\n...\n")
print('\n--------------------------------------------------')
try:
    result = subprocess.run(
        [
        str(exe),
        pipeline_id,
        'audio_wav',
        input_file,
        output_dir,
        '--samplerate',sample_rate, 
        '--satellite_number',satellite_number,
        '--sdrpp_noise_reduction','true'
        ],
        cwd = run_folder, # Runs it in this folder
        capture_output= True,
        text = True,
    )
except OSError as e:
    print(f"Couldn't start SatDump: {e}")
except: 
    print(f"Unkown error")
else:
    print(result.stdout)
    print(result.stderr)

    print('--------------------------------------------------')
    print(f"Successfully saved images in {output_dir}")
    print('--------------------------------------------------\n')

