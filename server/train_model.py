import os
import re
import string
import numpy as np
import pandas as pd
import tensorflow as tf
import transformers
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.utils import class_weight

# Configuration
MAX_LEN = 512  # BERT max length
BATCH_SIZE = 32  
EPOCHS = 20  # Increased epochs
MODEL_PATH = "models/personality_model.h5"
DATA_PATH = "sample_data/mbti_sample_dataset.csv"

# Output classes
PER_TYPES = ['ENFJ','ENFP','ENTJ','ENTP','ESFJ','ESFP','ESTJ','ESTP','INFJ','INFP','INTJ','INTP','ISFJ','ISFP','ISTJ','ISTP']
TYPE_MAP = {t: i for i, t in enumerate(PER_TYPES)}

def clean_text(text):
    regex = re.compile('[%s]' % re.escape('|'))
    text = regex.sub(" ", text)
    words = str(text).split()
    words = [i.lower() + " " for i in words]
    words = [i for i in words if not "http" in i]
    words = " ".join(words)
    words = words.translate(words.maketrans('', '', string.punctuation))
    return words

def get_bert_embeddings(text_list, tokenizer, bert_model):
    print(f"Generating embeddings for {len(text_list)} samples...")
    embeddings = []
    
    # Process in batches to avoid OOM
    for i in range(0, len(text_list), BATCH_SIZE):
        batch_text = text_list[i:i+BATCH_SIZE]
        
        # Tokenize (Ensure list of strings)
        batch_text = [str(t) for t in batch_text]
        
        encodings = tokenizer(
            batch_text,
            max_length=MAX_LEN,
            truncation=True,
            padding=True, 
            return_tensors='tf'
        )
        
        # Get BERT output
        outputs = bert_model(encodings['input_ids'])
        # CLS token (first token)
        cls_output = outputs.last_hidden_state[:, 0, :]
        embeddings.append(cls_output.numpy())
        
        if (i+BATCH_SIZE) % 320 == 0:
             print(f"Processed {min(i+BATCH_SIZE, len(text_list))}/{len(text_list)}")
            
    return np.vstack(embeddings)

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir) # Ensure we work relative to script location

    print("Loading dataset...")
    try:
        df = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: Dataset not found at {DATA_PATH}")
        return

    print("Cleaning text...")
    df['clean_text'] = df['posts'].apply(clean_text)
    
    # Map types to integers
    df['type_idx'] = df['type'].apply(lambda x: TYPE_MAP.get(x, 0))
    
    # SHUFFLE and Sample to get a better distribution
    print("Shuffling and selecting samples...")
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    df = df.head(3000) # Increased from 600 to 3000 for better generalization
    
    print("Target Class Distribution:")
    print(df['type'].value_counts())
    
    # Load BERT
    print("Loading BERT model...")
    tokenizer = transformers.AutoTokenizer.from_pretrained('bert-base-uncased')
    bert_model = transformers.TFBertModel.from_pretrained("bert-base-uncased")
    bert_model.trainable = False  # Freeze BERT layers to preserve pre-trained features
    
    print(f"Total samples: {len(df)}")
    
    X = df['clean_text'].tolist()
    y = df['type_idx'].values
    
    # Generate Embeddings (Feature Extraction)
    X_embeddings = get_bert_embeddings(X, tokenizer, bert_model)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X_embeddings, y, test_size=0.2, random_state=42)
    
    # Calculate Class Weights to handle imbalance
    class_weights = class_weight.compute_class_weight(
        class_weight='balanced',
        classes=np.unique(y_train),
        y=y_train
    )
    class_weight_dict = dict(enumerate(class_weights))
    print("Class weights computed:")
    for i, w in class_weight_dict.items():
        print(f"  Class {i}: {w:.4f}")
    
    print("Building classifier...")
    # Improved Architecture
    input_layer = tf.keras.layers.Input(shape=(768,), name="bert_output")
    x = tf.keras.layers.Dense(64, activation='relu')(input_layer)
    x = tf.keras.layers.Dropout(0.3)(x)
    output_layer = tf.keras.layers.Dense(16, activation='softmax', name='dense_output')(x) 
    
    model = tf.keras.models.Model(inputs=input_layer, outputs=output_layer)
    
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    print("Training classifier...")
    model.fit(
        X_train, y_train,
        validation_data=(X_test, y_test),
        epochs=15,
        batch_size=32,
        class_weight=class_weight_dict
    )
    
    print("Saving model...")
    if not os.path.exists('models'):
        os.makedirs('models')
        
    model.save_weights(MODEL_PATH)
    print(f"Model weights saved to {MODEL_PATH}")
    print("Training complete.")

if __name__ == "__main__":
    main()
