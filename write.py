from pydub import AudioSegment
import subprocess
import os
import sys
from pydub.utils import which

C2PATool_PATH = r'c2patool.exe'
FFMPEG_PATH = r'ffmpeg.exe'
MANIFEST_PATH = r'manifest.json'


def convert_to_m4a(input_file):
    base = os.path.splitext(input_file)[0]
    output_file = f"{base}.m4a"
    print(f"Converting {input_file} to {output_file} ...")
    subprocess.run([
        FFMPEG_PATH, '-i', input_file, '-c:a', 'aac', '-b:a', '192k', output_file
    ], check=True)
    return output_file

def sign_with_c2pa(input_file):
    signed_file = input_file.replace('.m4a', '_signed.m4a')
    print(f"Signing {input_file} with C2PA ...")
    subprocess.run([
        C2PATool_PATH, input_file,
        '-m', MANIFEST_PATH,
        '-o', signed_file
    ], check=True)
    return signed_file

def convert_back_to_original_format(signed_m4a_file, original_ext):
    base = os.path.splitext(signed_m4a_file)[0]
    output_file = f"{base}.{original_ext}"
    print(f"Converting {signed_m4a_file} to {output_file} ...")
    subprocess.run([
        FFMPEG_PATH, '-i', signed_m4a_file, '-c:a', 'copy', output_file
    ], check=True)
    return output_file

def main(input_file):
    ext = os.path.splitext(input_file)[1].lower().replace('.', '')
    
    # Step 1: Convert to M4A if needed
    if ext in ['wav', 'mp3']:
        m4a_file = convert_to_m4a(input_file)
    elif ext in ['m4a', 'mp4']:
        m4a_file = input_file
    else:
        print(f"Unsupported format: {ext}")
        sys.exit(1)
    
    # Step 2: Sign with C2PA
    signed_m4a = sign_with_c2pa(m4a_file)

    # Step 3: Convert signed M4A back to original format
    print(f"⚠ Note: The C2PA manifest is *only* embedded in {signed_m4a}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python c2pa_audio_signer.py <audio_file>")
        sys.exit(1)

    audio_file = sys.argv[1]
    if not os.path.exists(audio_file):
        print(f"File not found: {audio_file}")
        sys.exit(1)

    main(audio_file)