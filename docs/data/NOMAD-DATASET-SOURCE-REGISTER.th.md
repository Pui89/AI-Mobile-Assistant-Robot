# AI NOMAD — ทะเบียนแหล่ง Dataset และสื่อ

**สถานะ:** คัดกรองแหล่งข้อมูลเบื้องต้นเท่านั้น ยังไม่มีแหล่งใดในรายการนี้ที่ดาวน์โหลด อนุมัติให้ฝึกโมเดล หรือนำเข้าสู่ Pipeline ของ PUI89 แล้ว

## 1. กฎการคัดกรอง

- ตรวจสอบ Dataset รุ่นที่แน่นอน และแยกตรวจสิทธิ์ของ Media/Model/Code แต่ละส่วน
- การอนุญาตเชิงพาณิชย์เพียงอย่างเดียวยังไม่พอ ต้องตรวจสิทธิ์ ML Training, Modification, Derived Outputs, Redistribution และ Product Deployment ตามการใช้งานจริง
- ปฏิบัติตาม Attribution และ ShareAlike หากเงื่อนไขขัดกับการจัดจำหน่ายผลิตภัณฑ์ของ PUI89 ให้พักหรือคัดออก
- บันทึก Publisher, URL, Release/Version, วันที่ตรวจ, ข้อความใบอนุญาต, Rights Holder, แหล่งกำเนิด, Checksum, งานที่จะใช้, การตรวจ Privacy/Consent และผู้ตรวจ
- ห้ามถือว่า Badge ของ Platform, Metadata ของ Mirror, ใบอนุญาตของ Aggregator หรือใบอนุญาต Code ระดับ Repository เป็นหลักฐานสิทธิ์ของ Asset ทุกชิ้น
- ทะเบียนนี้ไม่ได้อนุมัติการดาวน์โหลด การดึง Model การสร้างบัญชี การใช้บริการเสียเงิน หรือ Compute ใด ๆ

## 2. ผลคัดกรองแหล่งข้อมูลเบื้องต้น

| แหล่งข้อมูล | จริง / จำลอง | ความเกี่ยวข้องกับ NOMAD | สิทธิ์ที่ประกาศไว้ | ผลคัดกรอง | ข้อจำกัดสำคัญ |
|---|---|---|---|---|---|
| [TartanGround — เว็บไซต์ทางการ](https://tartanair.org/tartanground/) | จำลอง | Ground-Robot Navigation; ภาพ Stereo 360°, Depth, Semantic, LiDAR, IMU, Pose และ Occupancy | Dataset: CC BY 4.0; Toolkit: MIT | **CANDIDATE — SIMULATION ONLY** | ใช้ทดสอบ Simulation Baseline และ Pipeline เท่านั้น ไม่ใช่หลักฐานสมรรถนะจากโลกจริง ต้องตรวจไฟล์ Release และ Attribution ก่อนใช้ |
| [TartanAir V2 — เอกสารทางการ](https://tartanair.org/) | จำลอง | RGB/Video, Depth, Segmentation, Pose, LiDAR, IMU, Fisheye/Panorama และ SLAM/Navigation | Dataset: CC BY 4.0; Toolkit: MIT | **CANDIDATE — SIMULATION ONLY** | ห้ามเรียกภาพ Render ว่าภาพจากโลกจริง ต้องตรวจ Release และ Asset ที่รวมมาด้วย |
| [GrandTour — เว็บไซต์ Dataset ทางการ](https://grand-tour.leggedrobotics.com/) | บันทึกหุ่นยนต์จริง ANYmal แบบสี่ขา | Multimodal Perception, Sensor Calibration และสภาพแวดล้อม Indoor/Outdoor | เว็บไซต์ระบุ CC BY-SA 4.0 แต่ ETH Research Collection ระบุ “In Copyright — Non-Commercial Use Permitted” | **ON HOLD — RIGHTS CONFLICT** | ห้ามดาวน์โหลดหรือใช้ฝึกเชิงพาณิชย์จนกว่าเจ้าของสิทธิ์จะชี้แจงเป็นลายลักษณ์อักษรสำหรับ Release ที่แน่นอน และเป็น Dataset หุ่นยนต์สี่ขา ไม่ใช่ฐานล้อสี่ล้อของ NOMAD |
| [Open Images — README ทางการ](https://github.com/openimages/dataset/blob/main/READMEV2.md) | ภาพถ่ายจริง | Pretraining/Evaluation สำหรับ Object และ Scene Detection ทั่วไป | Annotation: CC BY 4.0; ภาพระบุ CC BY 2.0 แต่ Publisher ระบุให้ตรวจใบอนุญาตของแต่ละภาพ | **ON HOLD — ITEM-LEVEL REVIEW** | ไม่มีการอนุมัติแบบครอบคลุม ต้องตรวจ Source/Licence ของภาพแต่ละภาพ รวมถึง Privacy/บุคคลและ ML Use |
| [Berkeley GNM / RECON catalog](https://www.tensorflow.org/datasets/catalog/berkeley_gnm_recon) | บันทึกการนำทางหุ่นยนต์ล้อจริง | ภาพนำทาง Trajectory และการ Generalize ข้ามหุ่นยนต์ | หน้า Catalog ที่ตรวจยังไม่ยืนยันใบอนุญาตของ Asset ต้นฉบับอย่างชัดเจน | **ON HOLD — LICENCE UNVERIFIED** | ห้ามอนุมานสิทธิ์จาก TFDS Wrapper หรือการ Repackage ต้องตรวจเงื่อนไขจาก Publisher ต้นฉบับ |
| [Berkeley GNM / Cory Hall catalog](https://www.tensorflow.org/datasets/catalog/berkeley_gnm_cory_hall) | บันทึกหุ่นยนต์จริงในโถงทางเดิน | Indoor Corridor Navigation และ Perception | หน้า Catalog ที่ตรวจยังไม่ยืนยันใบอนุญาตของ Asset ต้นฉบับอย่างชัดเจน | **ON HOLD — LICENCE UNVERIFIED** | ต้องหา Rights Statement ของ Asset ต้นฉบับก่อนดาวน์โหลดหรือใช้งาน |
| [Hugging Face mobile-robot-navigation-and-mobile-manipulation package](https://huggingface.co/datasets/williamTLmiller/mobile-robot-navigation-and-mobile-manipulation) | รวม Dataset จริงหลายชุด | ใช้เป็นดัชนีค้นหา Dataset หุ่นยนต์ล้อและ Mobile Manipulation | Package นี้ระบุ CC BY-NC 4.0 | **EXCLUDED — THIS PACKAGE** | ใบอนุญาต Non-Commercial ขัดกับกฎ Commercial-Use-Only ของ PUI89 ส่วน Dataset ต้นทางแต่ละชุดต้องตรวจแยกจาก Publisher ต้นฉบับ |

## 3. ลำดับการดำเนินงาน

1. เริ่มจาก TartanGround และ TartanAir V2 ในฐานะ **Simulation-only candidates** หลังตรวจ Release/Asset ใช้ทดสอบ Loader, Annotation, Split Logic และ Metric โดยแยกจากหลักฐานโลกจริงอย่างชัดเจน
2. ขอให้เจ้าของสิทธิ์ GrandTour ชี้แจงความขัดแย้งของใบอนุญาตก่อนใช้งาน ห้ามเลี่ยงผ่าน Mirror
3. ตรวจเงื่อนไขจาก Publisher ต้นฉบับของ GNM/RECON และ Cory Hall ทั้งสองรายการต้อง ON HOLD จนกว่าจะพบสิทธิ์ Commercial ML ที่ชัดเจน
4. หากพิจารณา Open Images ต้องสร้าง Manifest รายภาพและตรวจ Source/Licence ของแต่ละภาพ หากทำไม่ได้ห้ามนำเข้า
5. ให้ความสำคัญกับการเก็บภาพ/ข้อมูล NOMAD โดย PUI89 เองในอนาคต ภายใต้ Capture Protocol, Consent/Privacy และเอกสารสิทธิ์ที่ชัดเจน

## 4. ข้อมูลที่ต้องบันทึกเมื่อนำเข้า

ใช้หนึ่งแถวต่อ Asset หรือ Dataset Release ที่แน่นอน โดยมีฟิลด์:

- `asset_id`, `source_name`, `source_url`, `publisher`, `release_version`
- `real_or_simulated`, `modality`, `intended_task`, `capture_environment`
- `rights_holder`, `licence_name`, `licence_version`, `licence_url`
- `commercial_use`, `ml_training`, `modification`, `derived_outputs`, `redistribution`, `deployment`
- `attribution_requirements`, `sharealike_requirements`, `privacy_consent_review`
- `origin_review`, `retrieval_date`, `checksum`, `reviewer`, `decision`, `decision_rationale`

ผลการตัดสินที่อนุญาต: **APPROVED**, **ON HOLD**, **EXCLUDED** การพบใบอนุญาตที่ดูเหมือนเปิดกว้างไม่ได้ทำให้ Asset ผ่านอนุมัติโดยอัตโนมัติ ต้องตรวจสิทธิ์ของ Asset จริงทุกชิ้น

## 5. การแยกประเภทหลักฐาน

แยกข้อมูลเป็น:
- **REAL-WORLD** — สภาพแวดล้อมจริงและการทดสอบหุ่นยนต์/Sensor จริง
- **SIMULATION** — สภาพแวดล้อม Render/Synthetic, Trajectory และ Sensor Output จำลอง
- **PUI89-CAPTURED** — ภาพและ Sensor Log ที่ PUI89 เก็บเองภายใต้สิทธิ์ที่บันทึกไว้
- **REFERENCE-ONLY** — ภาพจากบทความ ภาพผลิตภัณฑ์ หรือสื่อบนเว็บที่ยังไม่ผ่านสิทธิ์สำหรับ Training

ห้ามรวมประเภทเหล่านี้โดยไม่มี Label ที่ชัดเจนใน Metadata, รายงานทดลอง และภาพประกอบงานตีพิมพ์

## 6. สถานะปัจจุบัน

ทะเบียนนี้เป็นเพียงการตรวจสิทธิ์เบื้องต้นจากเอกสารออนไลน์ ยังไม่มีการดาวน์โหลดหรือนำข้อมูลเข้า Pipeline และยังไม่มี Dataset ใดได้รับอนุมัติสำหรับฝึก NOMAD ขั้นตอนถัดไปคือยืนยันสิทธิ์ของ Release ที่แน่นอน แล้วจึงตรวจ Metadata/ตัวอย่างขนาดเล็กแบบควบคุมหลังได้รับอนุมัติเท่านั้น


## 7. อัปเดตการตรวจสิทธิ์ — แหล่งข้อมูลหุ่นยนต์ล้อจากโลกจริง

ส่วนนี้บันทึกผลตรวจหน้า Publisher และ Dataset Card เพิ่มเติม คำว่า **CANDIDATE** หมายถึง Metadata สาธารณะแสดงใบอนุญาตที่อาจสอดคล้องกับนโยบายเท่านั้น ยังไม่ใช่การอนุมัติขั้นสุดท้ายให้ PUI89 นำเข้า ฝึกโมเดล หรือ Deploy ต้องตรวจไฟล์ Release จริง ใบอนุญาต Provenance จากต้นทาง สิทธิ์บุคคลที่สาม และแหล่งกำเนิดก่อนนำเข้า

| แหล่งข้อมูล | หลักฐานสาธารณะที่ตรวจ | ความเกี่ยวข้องกับ NOMAD | ผลปัจจุบัน | สิ่งที่ต้องตรวจต่อ |
|---|---|---|---|---|
| [Husky UAL LiDAR-Inertial Dataset](https://w3.ual.es/~jlblanco/datasets/husky-ual-lidar-inertial-dataset/) / [Hugging Face Release](https://huggingface.co/datasets/jlblancoc/ual-husky-campus) | Publisher ระบุ CC BY 4.0; Release ระบุ ROS 2 MCAP, Ouster OS0-32, Velodyne VLP-16 (สอง Sequence แรก), กล้อง Point Grey Bumblebee2, Ouster IMU, HandsFree 9-axis IMU จาก Taobotics, Wheel Odometry, u-blox GNSS และ NovAtel ใน Calibration; Release ล่าสุดระบุ Blur ใบหน้าและป้ายทะเบียน; ขนาด Sequence 9.0–69.1 GB และ MOLA Tutorial Subset 74 MB (Publisher ระบุไฟล์ที่เกี่ยวข้อง 69 MB) | **สูง** — Navigation หุ่นยนต์ล้อจริง เส้นทางมหาวิทยาลัย คนเดินเท้า Sensor Fusion และ Ground-truth Evaluation | **ON HOLD — CHINA-ORIGIN SENSOR CHANNEL** | Taobotics เป็น Supplier จาก Shenzhen ประเทศจีน และ Dataset มี Topic HandsFree IMU (/a200_0812/taobotics/imu); ไม่ผ่านนโยบาย China-origin Supplier หากใช้ทั้งชุด พิจารณาเฉพาะ Topic ที่ไม่ใช่ Taobotics และตัด Calibration/Derived Output ที่พึ่งพาออกได้เฉพาะเมื่อผ่านการทบทวนนโยบาย ตรวจ Manifest, Supplier Origin, Attribution และ Privacy ก่อน ยังไม่อนุญาตดาวน์โหลด |
| [Berkeley GNM RECON — LeRobot Dataset Card](https://huggingface.co/datasets/lerobot/berkeley_gnm_recon) | Card ของ LeRobot แสดง Metadata Apache-2.0; 11,834 Episodes, 3 fps, Video 160×120 และ State/Action Records แต่หน้า Publisher ต้นฉบับที่ตรวจยังไม่ระบุใบอนุญาตของ Recording ต้นทาง | **สูง** — Trajectory การนำทางหุ่นยนต์ล้อจริงและวิดีโอความละเอียดต่ำ | **ON HOLD — UPSTREAM RIGHTS UNVERIFIED** | Apache-2.0 บน Card ที่แปลง/เผยแพร่ซ้ำไม่ใช่หลักฐานว่า Recording ต้นฉบับได้รับใบอนุญาตใหม่ ต้องมีหลักฐานสิทธิ์จากเจ้าของข้อมูลต้นทางที่ครอบคลุม ML/Commercial Use |
| [Berkeley GNM Cory Hall — LeRobot Dataset Card](https://huggingface.co/datasets/lerobot/berkeley_gnm_cory_hall) | Card ของ LeRobot แสดง Metadata Apache-2.0; 7,331 Episodes, 5 fps, Video 86×64 และ State/Action Records แต่เอกสาร GNM ที่ตรวจยังไม่ยืนยันใบอนุญาตแยกสำหรับ Recording ต้นทาง | **ปานกลาง–สูง** — การนำทางล้อจริงในอาคาร แต่ความละเอียดภาพต่ำและ Platform ต่างจาก NOMAD | **ON HOLD — UPSTREAM RIGHTS UNVERIFIED** | Apache-2.0 บน Card ที่แปลง/เผยแพร่ซ้ำไม่ใช่หลักฐานว่า Recording ต้นฉบับได้รับใบอนุญาตใหม่ ต้องมีหลักฐานสิทธิ์จากเจ้าของข้อมูลต้นทางที่ครอบคลุม ML/Commercial Use |
| [Málaga Urban Dataset](https://w3.ual.es/~jlblanco/datasets/malaga-urban-dataset/) | Publisher ระบุ CC BY 4.0; ข้อมูลรถยนต์ในเมืองจริง Stereo 20 fps, Laser Scanner 5 ตัว และ GPS/IMU; ระยะ 36.8 กม. แพ็กเกจภาพ Stereo ดิบระบุขนาด 47.7 GB | **ปานกลาง** — Perception กลางแจ้ง Visual Odometry และฉากเมืองที่มีการเคลื่อนไหว แต่ไม่ใช่ Dataset หุ่นยนต์ผู้ช่วยเคลื่อนที่ | **ON HOLD — PRIVACY / SCOPE REVIEW** | ตรวจ Privacy และสิทธิ์ภาพบุคคลที่สามของ Image Subset จริง Attribution แหล่งกำเนิด และ ML Use ห้ามดาวน์โหลดแพ็กเกจ 47.7 GB ในขั้นตอนนี้ |
| [Omnidirectional Mobile Robot Dataset — DaRUS](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/darus-1845) | Metadata ระบุ CC BY 4.0 และข้อมูล Input/Output จากการทดลองหุ่นยนต์เคลื่อนที่แบบ Omnidirectional จริง แต่ไฟล์ MAT หลักถูกจำกัดสิทธิ์ / ต้อง Request Access | **ปานกลาง–สูง** — ใช้ศึกษาพลวัตฐานล้อและ Regression แต่ไม่มีข้อมูลภาพ/วิดีโอ Perception | **ON HOLD — ACCESS RESTRICTED** | ขอและตรวจเงื่อนไขการเข้าถึงไฟล์จริงและการยืนยันจากเจ้าของสิทธิ์ Metadata สาธารณะไม่ใช่ไฟล์ข้อมูลสำหรับ Training |
| [GrandTour](https://grand-tour.leggedrobotics.com/) / [ETH Research Collection record](https://www.research-collection.ethz.ch/items/a4bf4f1b-e536-483e-9396-f8aee248bcee) | เว็บไซต์ Dataset ทางการระบุ CC BY-SA 4.0 และอนุญาตเชิงพาณิชย์ แต่ ETH Catalogue ระบุ “In Copyright — Non-Commercial Use Permitted” และอยู่ในสถานะ Review | **ปานกลาง** — Sensor ข้อมูลจริงจากหุ่นยนต์สี่ขา แต่ไม่ใช่ฐานล้อ | **ON HOLD — RIGHTS CONFLICT** | ขอคำชี้แจงเป็นลายลักษณ์อักษรจากเจ้าของสิทธิ์/Repository สำหรับ Release ที่แน่นอน ห้ามใช้จนกว่าจะแก้ข้อขัดแย้ง |

### การตีความ Aggregate Package ของ Hugging Face ให้ถูกต้อง

[mobile-robot-navigation-and-mobile-manipulation aggregate](https://huggingface.co/datasets/williamTLmiller/mobile-robot-navigation-and-mobile-manipulation) แสดงใบอนุญาต **CC BY-NC 4.0 สำหรับ Package นี้** แต่ตาราง Source แยกต่างหากระบุ Apache-2.0 สำหรับ Dataset ต้นทาง LeRobot GNM RECON และ Cory Hall ดังนั้น:
- **EXCLUDED:** ห้ามใช้หรือ Redistribute Aggregate Package ภายใต้ CC BY-NC สำหรับงานเชิงพาณิชย์ของ PUI89
- **ON HOLD:** แม้ LeRobot Card ทั้งสองรายการแสดง Apache-2.0 แต่ Metadata ดังกล่าวยังไม่ยืนยันสิทธิ์ของ Recording จาก Berkeley ต้นทาง ห้ามนำไปใช้ฝึกเชิงพาณิชย์จนกว่าเจ้าของสิทธิ์หรือเงื่อนไข Release ต้นฉบับจะยืนยันสิทธิ์ของข้อมูลและ ML/Commercial Use อย่างชัดเจน
- ห้ามคัดลอกไฟล์หรือ Metadata จาก Aggregate Package เข้า Commercial Pipeline เพียงเพราะ Dataset ต้นทางมีใบอนุญาตที่เปิดกว้าง ต้องยืนยัน Provenance และขอบเขตใบอนุญาตของแต่ละไฟล์ก่อน

## 8. สถานะการนำเข้า Metadata เท่านั้น

บันทึก Metadata สาธารณะของ Candidate ข้างต้นแล้ว แต่ยังไม่ใช่การนำเข้าข้อมูลดิบ:
- ไม่มีการดาวน์โหลดภาพ วิดีโอ ROS Bag ไฟล์ MAT Model หรือ Dataset Archive
- ยังไม่มีการ Extract หรือ Label เฟรมตัวอย่าง
- ยังไม่มี Dataset ใดได้รับอนุมัติให้ฝึกโมเดลหรือ Deploy ในผลิตภัณฑ์
- ไม่มีการใช้บริการเสียเงิน Compute บัญชี หรือการซื้อใด ๆ
- การตรวจแหล่งกำเนิดยังคงรอดำเนินการสำหรับทุก Candidate ห้ามอนุมานแหล่งกำเนิดของ Supplier หรือ Hardware จากประเทศของ Publisher

**ขั้นตอนถัดไป:** ตรวจ Provenance ของ Release ที่แน่นอน Licence File และ Origin ให้ครบก่อน จากนั้นจึงจัดทำแผนตรวจ Sample ขนาดเล็ก โดยระบุไฟล์ ขนาด วิธีประมวลผลที่อนุญาต Privacy Controls และ Checksum ก่อนดาวน์โหลดใด ๆ


## 9. การแก้ไขผลตรวจ Provenance — Berkeley GNM Derivatives

หลังตรวจแหล่งข้อมูลต้นทางอย่างเข้มงวดขึ้น จึงปรับสถานะ LeRobot Derivatives ทั้งสองรายการ:

- [หน้า Publisher ต้นฉบับของ RECON](https://rail.eecs.berkeley.edu/datasets/recon-navigation/) อธิบาย Trajectory จากโลกจริงและลิงก์ดาวน์โหลด แต่หน้าเว็บที่ตรวจยังไม่ระบุ Dataset Licence หรือสิทธิ์ Commercial ML Training
- [รายงานทางเทคนิค Berkeley GNM](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/Archive/EECS-2024-166.pdf) ระบุ RECON และ Cory Hall เป็น Dataset ต้นทางที่นำมารวมกัน ซึ่งยืนยัน Provenance ในเชิงงานวิจัย แต่ไม่ได้เป็นการให้ใบอนุญาตสำหรับ Recording ต้นทางแต่ละชุด
- LeRobot Card ของ [GNM RECON](https://huggingface.co/datasets/lerobot/berkeley_gnm_recon) และ [Cory Hall](https://huggingface.co/datasets/lerobot/berkeley_gnm_cory_hall) แสดง Metadata Apache-2.0 แต่ใบอนุญาตระดับ Card ของ Dataset ที่ถูกแปลงแล้วไม่เพียงพอที่จะยืนยันว่าเจ้าของสิทธิ์อนุญาตให้ใช้ Video/Trajectory ต้นฉบับภายใต้ใบอนุญาตดังกล่าว
- ดังนั้นทั้งสองรายการจึงเป็น **ON HOLD — UPSTREAM RIGHTS UNVERIFIED** ห้ามดาวน์โหลด นำเข้า ฝึกโมเดล หรือ Redistribute เพื่อ PUI89 Commercial Work จนกว่าจะมีหนังสืออนุญาตหรือเงื่อนไข Release ต้นฉบับที่เชื่อถือได้ ครอบคลุม Recording และ Commercial ML Use ที่ต้องการ
- Aggregate Package ที่เป็น CC BY-NC ยังคง **EXCLUDED**

### ขอบเขต Provenance ของ Husky UAL

Publisher ของ Husky UAL ระบุผู้จัดทำและบริบทของ University of Almería อธิบาย 6 Sequence จาก Clearpath Husky จริง พร้อมระบบ Sensor/ROS 2 และระบุ CC BY 4.0 สำหรับทุก Sequence จึงเป็นหลักฐานสิทธิ์จากแหล่งต้นทางที่ชัดกว่า Badge บน Card ที่ถูกแปลง อย่างไรก็ตาม ข้อมูลนี้ยังไม่ยืนยันประเทศต้นกำเนิดของ Sensor/Component ทุกชิ้น หรือสิทธิ์บุคคลที่สามนอกเหนือจากใบอนุญาต Dataset ที่ Publisher ระบุ ให้คงสถานะ **CANDIDATE — RIGHTS INDICATED** จนกว่าจะตรวจไฟล์ Release จริง Notices แหล่งกำเนิด Hardware/Supplier และ Privacy ที่เหลือ ห้ามถือว่าทะเบียนนี้อนุญาตให้ดาวน์โหลดข้อมูลดิบ

**ขอบเขตหลักฐานที่ไม่เปลี่ยนแปลง:** การตรวจนี้ใช้เฉพาะหน้าเว็บและ Metadata สาธารณะ ไม่มีการดาวน์โหลด Dataset ดิบ ภาพ วิดีโอ ROS Bag Model หรือ Archive ไม่มีการตรวจ Sample และยังไม่มีแหล่งใดได้รับอนุมัติให้ Training หรือ Deployment


## 10. Husky UAL — ตรวจ Release และแหล่งกำเนิด Supplier (2026-12-05)

### รายการ Release และขนาดข้อมูลที่ระบุโดย Publisher

หน้า Publisher ปัจจุบันเชื่อมไปยัง Hugging Face Dataset jlblancoc/ual-husky-campus ซึ่งมี 6 Campus Sequences, Calibration Sequence, Calibration Files, RTK Antenna Ground Truth, Evaluation Script และ MOLA Tutorial Subset ขนาดไฟล์ที่ประกาศไว้ค่อนข้างใหญ่: Sequence 00 = 9.0 GB; 01 = 23.4 GB; 02 = 14.2 GB; 03 = 57.0 GB; 04 = 69.1 GB; 05 = 38.4 GB; Calibration = 12.9 GB ส่วน Tutorial Subset ระบุ 74 MB ใน MOLA Tutorial (หน้า Publisher ระบุไฟล์ที่เกี่ยวข้อง 69 MB) ตัวเลขเหล่านี้เป็นขนาดที่ Publisher ประกาศ ไม่ใช่ไฟล์ที่ PUI89 ดาวน์โหลดแล้ว

Tutorial Subset 74 MB มีอย่างน้อย Wheel Odometry, Topic จาก HandsFree/Taobotics IMU และ Topic จาก IMU ภายใน Ouster LiDAR โดย Taobotics Topic คือ /a200_0812/taobotics/imu และ Ouster Topic คือ /a200_0812/ouster/imu ยังไม่สามารถประเมินขนาดไฟล์หลัง Filter ได้อย่างน่าเชื่อถือโดยไม่ตรวจ Archive ซึ่งยังไม่ได้รับอนุญาตให้ดาวน์โหลด

### ผลตรวจแหล่งกำเนิด Hardware/Supplier

| Component | Supplier / ที่ตั้งองค์กรตามข้อมูลสาธารณะ | ผลตรวจแหล่งกำเนิด |
|---|---|---|
| Husky A200 Platform | Clearpath Robotics, Ontario, Canada; Rockwell Automation (US) เข้าซื้อกิจการในปี 2023 | ไม่พบว่า Supplier ของ Platform มีต้นกำเนิดจากจีน แต่ไม่พบประเทศผลิตของเครื่องจริง |
| Ouster OS0-32 / OS1-128 | Ouster มีสำนักงานใหญ่ San Francisco, US | Supplier HQ อยู่ US; ประเทศผลิตของ Unit นี้ยังไม่ยืนยัน |
| Velodyne VLP-16 | Velodyne (US; ภายหลังรวมกับ Ouster) | Supplier จาก US; ประเทศผลิต Unit จริงยังไม่ยืนยัน |
| Bumblebee2 Stereo Camera | Point Grey Research, Canada | Supplier จาก Canada; ประเทศผลิต Unit จริงยังไม่ยืนยัน |
| HandsFree 9-axis IMU | Taobotics / Shenzhen Taobotics, Shenzhen, China | **ยืนยัน Supplier จากจีน**; หน้า Dataset ไม่ระบุรุ่น IMU ที่ใช้ใน Recording อย่างแน่นอน |
| u-blox ZED-F9P / u-blox 7 GNSS | u-blox, Switzerland | Supplier HQ Switzerland; ประเทศผลิต Unit จริงยังไม่ยืนยัน |
| NovAtel SPAN-IGM-A1 Calibration Receiver | NovAtel, Canada; อยู่ในกลุ่ม Hexagon (Sweden) | Supplier จาก Canada/กลุ่มบริษัท Sweden; ประเทศผลิต Unit จริงยังไม่ยืนยัน |
| Robot PC และ Auxiliary Components บางรายการ | Publisher ไม่ระบุรุ่นหรือ Vendor | **ยังไม่ทราบแหล่งกำเนิด** |

ประเทศสำนักงานใหญ่หรือ Corporate Origin ไม่ใช่หลักฐานยืนยันประเทศผลิตของ Component ที่มี Serial Number เฉพาะ ให้ถือเป็นการคัดกรอง Supplier เบื้องต้น ไม่ใช่การรับรอง BOM ครบถ้วน

### การตัดสินใจและขั้นตอนที่อาจอนุญาต

**ผล: ON HOLD — CHINA-ORIGIN SENSOR CHANNEL.** Dataset ที่เผยแพร่ทั้งชุดยังไม่ผ่านการนำเข้า PUI89 เพราะมีข้อมูลจาก Taobotics IMU ซึ่งเป็น Supplier จากจีน Dataset ถูกบันทึกใน Spain และ Publisher ระบุ CC BY 4.0; ประเด็นคือ Hardware/Supplier Channel ที่ทราบว่ามาจากจีน และยังมี Component บางรายการที่ไม่ทราบแหล่งกำเนิด ไม่ใช่ประเทศที่บันทึก Dataset

แนวทางที่อาจพิจารณาได้คือใช้เฉพาะ Topic ที่ไม่ใช่ Taobotics เช่น Wheel Odometry และ Ouster IMU พร้อมตัด Taobotics IMU Stream รวมถึง Calibration, Fused Estimate หรือ Derived Output ที่พึ่งพาข้อมูลดังกล่าวออกทั้งหมด แนวทางนี้ยัง **NOT APPROVED** จนกว่านโยบาย PUI89 จะอนุญาตการตัดแยก Topic และมีการตรวจไฟล์จริง Tutorial Subset ขนาดเล็กยังไม่ได้รับอนุญาตให้ดาวน์โหลด

### Privacy และข้อจำกัด Evaluation

Hugging Face Release ปัจจุบันระบุว่า Blur ใบหน้าและป้ายทะเบียน และตรวจผลด้วยมือแล้ว Publisher ระบุว่า Bag รุ่นก่อนที่เผยแพร่บน Server มีเพียงการ Blur ใบหน้าเท่านั้น หากได้รับอนุญาตในอนาคต ต้องใช้ Release ปัจจุบันเท่านั้น

Coverage ของ RTK Ground Truth ระหว่างเคลื่อนที่แตกต่างกันตาม Sequence (19–92%) ห้ามถือ Epoch ที่ไม่มี RTK Fixed Solution เป็น Ground Truth ที่ถูกต้อง ส่วน Autonomous Navigation Sequence รายงานว่าหุ่นยนต์ไปถึง 8 จาก 15 เป้าหมายที่ Operator สั่ง เป็นผลการทดลองที่บันทึกไว้ ไม่ใช่การยืนยันสมรรถนะของ NOMAD

## 11. แหล่งข้อมูล AMR โลกจริงทางเลือก — SEW Multimodal AMR

[Repository เอกสาร SEW-Eurodrive](https://github.com/SEW-Eurodrive-Open-Source/Multimodal_AMR_dataset) อธิบาย Dataset จาก EFEU Campus/Urban Logistics AMR มี RGB, Thermal, ToF, 2D Laser Scanners, Radar, Ultrasonic และ 2D/3D Labels README ระบุ Dataset Licence เป็น **CC BY-SA 4.0** (เอกสาร CC BY 4.0; Demo Scripts MIT) ส่วน [Voxel51 Hugging Face Test-set Conversion](https://huggingface.co/datasets/Voxel51/SEW-Multimodal-AMR) มีขนาดประมาณ 3.97 GB และระบุ CC BY-SA 4.0 เช่นกัน ปัจจุบัน Publisher เปิด Release Version 1.3 แล้ว รายละเอียดขนาดไฟล์และ License ที่แก้ไขอยู่ในหัวข้อ 14

Sensor Brand ที่เอกสารระบุ ได้แก่ SICK, ESPROS, Baumer, FLIR, Texas Instruments และ Intel PC ไม่พบ Supplier จากจีนในรายชื่อที่ตรวจ แต่รุ่น Supplier ของ Ultrasonic ทั้ง 4 ตัว และประเทศผลิต/แหล่งกำเนิดของ Supplier ทุกชิ้นยังไม่ได้รับการยืนยัน Dataset นี้เหมาะกับ Multimodal Object Detection/Safety ที่มี Label ไม่ใช่ Continuous Navigation Trajectory ของ NOMAD

**ผล: ON HOLD — SHAREALIKE / AVAILABILITY / ORIGIN REVIEW** CC BY-SA 4.0 อาจสร้างภาระ ShareAlike ที่ไม่สอดคล้องกับการจัดจำหน่าย Product/Data แบบ Proprietary ต้องให้ผู้เชี่ยวชาญตรวจความเข้ากันได้ของ License และเงื่อนไขจาก Rights Holder ก่อนพิจารณา Commercial ML Use ห้ามดาวน์โหลด Preview 20 GB หรือ Main Archive 78 GB โดยไม่มีการอนุมัติแยกอย่างชัดเจน

การตรวจครั้งนี้ไม่มีการดาวน์โหลด Dataset ดิบ ภาพ วิดีโอ ROS Bag หรือ Archive ไม่มีการ Extract Sample, Label หรือ Training ไม่มีการใช้บริการเสียเงิน Account หรือ Compute

## 12. Simulation Baseline ที่ควรตรวจเป็นลำดับแรก — MVSim-LIO v2.1

หน้าอย่างเป็นทางการ: https://w3.ual.es/~jlblanco/datasets/mvsim-lio-benchmark/

Publisher ระบุ 15 Simulation Worlds และ 30 Trajectories (20.1 กม. / 148 นาที) ครอบคลุม Virtual Carriers 5 แบบ รวม Ground Robot ข้อมูลประกอบด้วย Ray-traced LiDAR พร้อม Per-point Timestamp และ Semantic Label, IMU 200 Hz, Wheel Odometry และ Ground Truth ของ Trajectory/Map ที่สร้างจาก Simulator โดยตรง ฉากประกอบด้วย Campus, ถนน, Tunnel, Forest, Orchard, Greenhouse, Warehouse, Office, บันได, Ramp และ Apartment

Generated Data ใช้ CC BY 4.0 และ Publisher ระบุชัดว่าอนุญาต Commercial Use และ Model Training เมื่อให้ Attribution ส่วน Generator/Code/Worlds/Trajectories/Sensor Definitions ใช้ BSD 3-Clause ให้ Pin Hugging Face Release v2.1 ชุดย่อยทุก Sequence ที่แนะนำมีขนาด 26 GB; Full Corpus มี 272 GB Rawlogs และ 101 GB Plain Text

**ผล: CANDIDATE — PRIORITY SIMULATION BASELINE** เป็นแหล่งข้อมูลที่มีหลักฐานสิทธิ์ชัดเจนที่สุดสำหรับพัฒนา Pipeline จำลอง LiDAR/IMU/Odometry, Uncertainty, Localization และ Sim-to-Real Evaluation ของ NOMAD แต่เป็น Simulation เท่านั้น ห้ามนับเป็นภาพ/วิดีโอโลกจริงหรือหลักฐานทดสอบผลิตภัณฑ์จริง ยังไม่มีการดาวน์โหลดข้อมูลหรือรัน Compute

## 13. Dataset อื่นจาก UAL — ข้อยกเว้นและ Candidate ที่จำกัดขอบเขตงาน

- **GREENBOT Greenhouse Dataset — EXCLUDED:** Official UAL Index ระบุ CC BY-NC-SA 3.0 ขัดกับ Commercial-use-only Policy ของ PUI89 ห้ามใช้ Training, Evaluation หรือ Product Work
- **Málaga Urban Dataset — ON HOLD / จำกัดขอบเขตงาน:** Publisher ระบุ CC BY 4.0 เป็นข้อมูลจราจรจริง มี Stereo, LiDAR 5 ตัว, GPS และ IMU (36.8 กม.) เป็นข้อมูลจากรถที่ติดตั้งเครื่องมือ ไม่ใช่ข้อมูล Mobile Base ของ NOMAD โดยตรง พิจารณาได้เฉพาะ External Road-scene/SLAM Robustness Reference หลังตรวจไฟล์จริง Privacy, Third-party Rights และ Sensor Origin
- **Málaga 2009 Dataset — ON HOLD / จำกัดขอบเขตงาน:** UAL Index ระบุ CC BY 4.0 และมี Outdoor Sequences 6 ชุด พร้อม RTK Ground Truth, Laser, Camera และ IMU แต่ Platform/Sensor Origin, สิทธิ์ไฟล์จริง และ Privacy ยังไม่ยืนยัน ไม่ใช่ Dataset สำหรับ Navigation ของ NOMAD Base โดยตรง

## 14. SEW Multimodal AMR — แก้ไขสถานะ Release ปี 2026

Repository ทางการปัจจุบันบันทึก Version 1.3 (2026): 15,921 Synchronized Key Frames แบ่งประมาณ 10k Train / 2.7k Validation / 3.2k Test มี RGB, Thermal, NIR, Depth/ToF, Radar, Laser และ Ultrasonic ปัจจุบันมีลิงก์ดาวน์โหลด: Preview 20 GB (แตกไฟล์ 39 GB), Main Archive 78 GB (แตกไฟล์ 162 GB) และ Preceding-frame Archive เพิ่มเติม 97 GB (แตกไฟล์ 194 GB) ข้อมูลนี้แก้ไขข้อความเก่าที่ระบุว่า Dataset ยังไม่พร้อมดาวน์โหลดและ Conversion 3.97 GB

Dataset ใช้ CC BY-SA 4.0; เอกสารใช้ CC BY 4.0; Demo Code ใช้ MIT ผู้ผลิต Sensor ที่เอกสารปัจจุบันระบุ ได้แก่ SICK, ESPROS, Baumer, FLIR และ Texas Instruments พร้อม Intel UP Xtreme PC แต่รุ่น/แหล่งกำเนิดของ Ultrasonic ทั้ง 4 ตัวและประเทศผลิตของอุปกรณ์จริงยังไม่ครบถ้วน ต้องตรวจความเข้ากันได้ทางกฎหมายของ CC BY-SA สำหรับ Commercial ML Training, Model Outputs, Dataset Derivatives และการจัดจำหน่าย Product แบบ Proprietary รวมถึง Privacy ของภาพและข้อจำกัดของฉากที่จัดเตรียมไว้

**ผล: ON HOLD — SHAREALIKE / ORIGIN / PRIVACY REVIEW** ยังไม่อนุญาตดาวน์โหลด แม้แต่ Preview ก็มีขนาด 20 GB / 39 GB หลังแตกไฟล์ ยังไม่มีการดาวน์โหลดข้อมูล

## 15. สรุปสถานะ Dataset ปัจจุบัน

| Source | สถานะ | เหตุผล |
|---|---|---|
| MVSim-LIO v2.1 | **CANDIDATE — PRIORITY SIMULATION** | CC BY 4.0 ระบุสิทธิ์ Commercial ML ชัดเจน; Simulation เท่านั้น |
| Husky UAL | **ON HOLD** | มี China-origin Taobotics IMU; แนวทาง Filter ยังไม่อนุมัติ |
| SEW Multimodal AMR 2026 v1.3 | **ON HOLD** | ต้องตรวจ CC BY-SA, Sensor Origin และ Privacy |
| GREENBOT | **EXCLUDED** | CC BY-NC-SA 3.0 |
| Málaga Urban / Málaga 2009 | **ON HOLD — TASK LIMITED** | ข้อมูลรถบนถนน ไม่ใช่ NOMAD Base โดยตรง; รอตรวจ Privacy/Origin |

การตรวจครั้งนี้ไม่มีการดาวน์โหลด Dataset ดิบ ภาพ วิดีโอ ROS Bag Archive หรือ Model ไม่มีการ Extract Sample, Label หรือ Training ไม่มีการใช้บริการเสียเงิน Account หรือ Compute
