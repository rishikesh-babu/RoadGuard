#!/usr/bin/env python
# coding: utf-8

import cv2 as cv
import os   
import json 


# ### File paths 

video_path = '../dataset/accident_benchmark/synthetic_videos/videos/head-on/Town03_head-on_clear_00.mp4'
json_path = '../dataset/accident_benchmark/synthetic_videos/annotations/Town03_head-on_clear_00.json/Town03_head-on_clear_00.json'
output_dir = '../dataset/accident_benchmark/output'


def writetofile(data) : 
    with open('../sample.json', 'w') as f : 
        json.dump(data, f, indent=4)


# ### Load Json Annotations 

with open(json_path, 'r') as f : 
    data = json.load(f)


base_annotations = data['base']
collision_annotation = data['collision']

first_iteration = base_annotations[0]['iteration']

base_by_iteration = {
    item['iteration']: item
    for item in base_annotations
}


collision_by_iteration = {}

for item in collision_annotation : 
    iteration = item['iteration']

    if iteration not in collision_by_iteration : 
        collision_by_iteration[iteration] = []

    collision_by_iteration[iteration].append(item)

writetofile(collision_by_iteration)


output_path = os.path.join(output_dir, 'Town03_annotated.mp4')
cap = cv.VideoCapture(video_path)

if not cap.isOpened() : 
    raise RuntimeError('Unable to open video file ')

total_frames = int(cap.get(cv.CAP_PROP_FRAME_COUNT))
total_fps = int(cap.get(cv.CAP_PROP_FPS))

width = int (cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int (cap.get(cv.CAP_PROP_FRAME_HEIGHT))

duration = total_frames / total_fps

print(f'Total frame: {total_frames}')
print(f'Total fps: {total_fps}')
print(f'Width: {width}')
print(f'Height: {height}')
print(f'Duration: {duration}')


# ### Validate frame and annotation mapping 

expected_iteration = set(range(first_iteration, first_iteration + total_frames))
available_iteration = set(base_by_iteration.keys())

missing_iterations = sorted(expected_iteration - available_iteration)
extra_iterations = sorted(available_iteration - expected_iteration) 

print(f'Missing iteration: {missing_iterations}')
print(f'Extra Iteration: {extra_iterations}')

if missing_iterations or extra_iterations : 
    cap.release() 
    raise ValueError(
        f"Annotation mismatch. Missing: {missing_iterations}, "
        f"Extra: {extra_iterations}"
    )

os.makedirs(output_dir, exist_ok=True)


# ### Create Output Video Writer

fourcc = cv.VideoWriter_fourcc(*'avc1')

writer = cv.VideoWriter(
    output_path,
    fourcc,
    total_fps,
    (width, height)
)

if not writer.isOpened() : 
    raise RuntimeError('Unable to create output video') 


# ### Process Video Frame

frame_index = 0

while True : 
    ret, frame = cap.read() 

    if not ret : 
        break

    # Match video frame with JSON iteration 
    iteration = first_iteration + frame_index

    frame_data = base_by_iteration[iteration] 

    # Get collision iteration from this iteration 
    collisions = collision_by_iteration.get(iteration, [])

    involved_ids = set() 

    for collision in collisions : 
        involved_ids.update(collision['ids'])

    # Draw vehicle bounding box
    for obj in frame_data["objects"]:

        vehicle_id = obj["id"]
        vehicle_tag = obj["tag"]
        bbox = obj["2d_bbox"]

        x1, y1 = bbox[0]
        x2, y2 = bbox[1]

        # Highlight vehicles involved in collisions
        if vehicle_id in involved_ids:
            color = (0, 0, 255)       # Red
            thickness = 3
        else:
            color = (0, 255, 0)       # Green
            thickness = 2

        # Draw vehicle rectangle
        cv.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            color,
            thickness
        )

        # Vehicle information
        label = f"ID: {vehicle_id} | Tag: {vehicle_tag}"

        cv.putText(
            frame,
            label,
            (x1, max(y1 - 8, 20)),
            cv.FONT_HERSHEY_SIMPLEX,
            0.55,
            color,
            2
        )

    # ----------------------------------------------
    # Draw collision bounding boxes
    # ----------------------------------------------

    for collision in collisions:

        bbox = collision["collision_bbox"]

        x1, y1 = bbox[0]
        x2, y2 = bbox[1]

        cv.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 0, 255),
            4
        )

        ids_text = ", ".join(
            str(vehicle_id)
            for vehicle_id in collision["ids"]
        )

        collision_label = f"COLLISION | Vehicles: {ids_text}"

        cv.putText(
            frame,
            collision_label,
            (x1, max(y1 - 12, 25)),
            cv.FONT_HERSHEY_SIMPLEX,
            0.75,
            (0, 0, 255),
            2
        )

    # ----------------------------------------------
    # Display information panel
    # ----------------------------------------------

    timestamp = frame_index / total_fps if total_fps > 0 else 0

    status = "COLLISION DETECTED" if collisions else "NO COLLISION"

    # Panel background
    cv.rectangle(
        frame,
        (10, 10),
        (390, 115),
        (30, 30, 30),
        -1
    )

    cv.putText(
        frame,
        "ROADGUARD - ACCIDENT ANNOTATION",
        (20, 35),
        cv.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        1
    )

    cv.putText(
        frame,
        f"Iteration: {iteration}",
        (20, 60),
        cv.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        1
    )

    cv.putText(
        frame,
        f"Time: {timestamp:.2f}s",
        (20, 85),
        cv.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        1
    )

    status_color = (0, 0, 255) if collisions else (0, 255, 0)

    cv.putText(
        frame,
        status,
        (20, 105),
        cv.FONT_HERSHEY_SIMPLEX,
        0.55,
        status_color,
        2
    )

    # ----------------------------------------------
    # Write annotated frame
    # ----------------------------------------------

    writer.write(frame)

    frame_index += 1

    if frame_index % 50 == 0:
        print(f"Processed {frame_index}/{total_frames} frames")


# --------------------------------------------------
# 7. Release resources
# --------------------------------------------------

cap.release()
writer.release()

print("\nAnnotation completed successfully!")
print("Total processed frames:", frame_index)
print("Output video:", output_path)

