
import os
import sys

def check_model():
    print("="*60)
    print("TypeSense Model Setup Helper")
    print("="*60)
    
    # Path setup
    base_dir = os.path.dirname(os.path.abspath(__file__))
    models_dir = os.path.join(base_dir, 'models')
    model_path = os.path.join(models_dir, 'personality_model.h5')
    
    print(f"Checking for model file at:\n{model_path}\n")
    
    if os.path.exists(model_path):
        size_mb = os.path.getsize(model_path) / (1024 * 1024)
        print(f"✅ SUCCESS: Model file found! ({size_mb:.2f} MB)")
        print("The application should run correctly.")
        return True
    else:
        print("❌ ERROR: Model file NOT found.")
        print("-" * 60)
        print("You must download the model weights manually.")
        print("The file is required for accurate predictions.")
        print("\nINSTRUCTIONS:")
        print("1. Download 'BERT_base_model.h5' from this link:")
        print("   https://drive.google.com/file/d/1u2aKcmZsZZO0z8tNexbEo252cQti-lXo/view")
        print("\n2. Rename the downloaded file to: personality_model.h5")
        print("\n3. Move the file to this folder:")
        print(f"   {models_dir}")
        print("-" * 60)
        return False

if __name__ == "__main__":
    check_model()
