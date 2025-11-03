# train.py - training script (same as in project doc)
import argparse
from pathlib import Path
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models, optimizers

IMG_SIZE = 224
BATCH_SIZE = 8

def build_model(num_classes):
    base = MobileNetV2(weights='imagenet', include_top=False, input_shape=(IMG_SIZE, IMG_SIZE, 3))
    base.trainable = False
    x = layers.GlobalAveragePooling2D()(base.output)
    x = layers.Dropout(0.3)(x)
    x = layers.Dense(128, activation='relu')(x)
    outputs = layers.Dense(num_classes, activation='softmax')(x)
    model = models.Model(inputs=base.input, outputs=outputs)
    model.compile(optimizer=optimizers.Adam(1e-4), loss='categorical_crossentropy', metrics=['accuracy'])
    return model

def main(args):
    data_dir = Path(args.data_dir)
    train_dir = data_dir / 'train'
    val_dir = data_dir / 'val'

    train_gen = ImageDataGenerator(rescale=1./255, rotation_range=20, width_shift_range=0.1,
                                   height_shift_range=0.1, horizontal_flip=True, zoom_range=0.1)
    val_gen = ImageDataGenerator(rescale=1./255)

    train_it = train_gen.flow_from_directory(str(train_dir), target_size=(IMG_SIZE, IMG_SIZE), batch_size=BATCH_SIZE, class_mode='categorical')
    val_it = val_gen.flow_from_directory(str(val_dir), target_size=(IMG_SIZE, IMG_SIZE), batch_size=BATCH_SIZE, class_mode='categorical')

    num_classes = len(train_it.class_indices)
    model = build_model(num_classes)
    print('Classes:', train_it.class_indices)

    callbacks = [
        tf.keras.callbacks.ModelCheckpoint('models/waste_classifier.h5', save_best_only=True, monitor='val_loss'),
        tf.keras.callbacks.EarlyStopping(patience=6, restore_best_weights=True)
    ]

    model.fit(train_it, validation_data=val_it, epochs=args.epochs, callbacks=callbacks)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--data_dir', required=True)
    parser.add_argument('--epochs', type=int, default=5)
    args = parser.parse_args()
    main(args)
