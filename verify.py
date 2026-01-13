import subprocess
import json
import sys

def extract_c2pa_manifest(file_path, c2patool_path="c2patool.exe"):
    try:
        result = subprocess.run(
            [c2patool_path, file_path, "--detailed"],
            capture_output=True, text=True, check=True
        )
        manifest = json.loads(result.stdout)
        return manifest
    except subprocess.CalledProcessError as e:
        print(f"Error running c2patool:\n{e.stderr}")
        return None
    except json.JSONDecodeError:
        print("Failed to parse manifest JSON")
        return None

def main():
    if len(sys.argv) != 2:
        print("Usage: python see.py <signed_file.m4a | .mp4>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    manifest = extract_c2pa_manifest(file_path)
    if manifest:
        try:
            manifests = manifest["manifests"]
            active = manifest["active_manifest"]
            assertion_store = manifests[active]["assertion_store"]
            
            print("Embedded assertions:")
            print(json.dumps(assertion_store, indent=2))

        except KeyError:
            print("⚠ No assertion store found in manifest.")

    else:
        print(" No manifest found or error occurred.")

if __name__ == "__main__":
    main()
