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
