# MVSim-SLAM-Bench v2.1 — แผนทะเบียนข้อมูลระดับไฟล์

**สถานะ: แผนตรวจ metadata เท่านั้น — ยังไม่อนุมัติดาวน์โหลดหรือฝึกโมเดล**

## แหล่งข้อมูลและรุ่นที่ตรึงไว้
- Repository ปัจจุบัน: https://huggingface.co/datasets/MOLAorg/MVSim-SLAM-Bench
- ชื่อเดิม: MVSim-LIO (ผู้เผยแพร่ระบุว่าลิงก์เดิมจะ redirect มายัง repository ปัจจุบัน)
- รุ่น: `v2.1` ต้องระบุ revision นี้โดยตรง ห้ามใช้ default branch ที่เปลี่ยนแปลงได้
- ใบอนุญาตชุดข้อมูลที่ผู้เผยแพร่ระบุ: CC BY 4.0 อนุญาตการใช้งานเชิงพาณิชย์และฝึกโมเดล โดยต้องให้ attribution ทั้งนี้ไม่ได้ทำให้เครื่องมือหรือ dependency อื่นได้รับใบอนุญาตเดียวกันโดยอัตโนมัติ
- Generator, worlds, trajectories, ground-truth tools และ evaluation code อยู่ใน repository แยก ใช้ BSD 3-Clause: https://github.com/MOLAorg/mvsim_lio_benchmark
- ผู้เผยแพร่กำหนดให้อ่าน `MANIFEST.tsv` ก่อน โดยมี `path`, `bytes`, `sha256` ของแต่ละไฟล์ และใช้ `SHA256SUMS` ตรวจสอบความถูกต้องหลังดาวน์โหลด

## การแก้ไขข้อมูลเดิมที่สำคัญ
Repository ปัจจุบันใช้ชื่อ **MVSim-SLAM-Bench** ผู้เผยแพร่ระบุ 15 worlds, 30 trajectories, 270 sequences/variants และข้อมูล rawlog รวมประมาณ 272 GB ตัวเลข 26 GB ที่เคยบันทึกไว้จะไม่นำมาใช้เป็นขนาดที่ยืนยันแล้วของ subset สำหรับ NOMAD ต้องคัดลอกขนาดและ checksum จริงจาก `MANIFEST.tsv` ของ revision `v2.1` เท่านั้น เอกสารนี้จึงไม่สร้างตัวเลขขึ้นเอง

## Subset ที่เสนอสำหรับ NOMAD — ยังไม่อนุมัติ
เสนอให้เริ่มจาก sequence ที่เป็น UGV จำนวน 5 รายการ:
1. `campus/long_tour` — การนำทางในพื้นที่ campus
2. `forest/crossing` — พื้นที่กลางแจ้งและพื้นผิวไม่เรียบ
3. `office/spins` — ทดสอบการหมุนและ yaw สูง
4. `rough_terrain/hill_loop` — การจำลองทางลาดและพื้นผิวขรุขระ
5. `warehouse/aisles` — การนำทางในทางเดินคลังสินค้า

เสนอใช้ sensor variant เดียวคือ `os1_32-real-rolling` ซึ่งเป็น LiDAR error model แบบ realistic และ rolling-shutter timing ในสภาพจำลอง ไม่ใช่ข้อมูลจากเซนเซอร์ OS1 จริง ห้ามรวม carrier ประเภท dog, legged, handheld หรือ car ใน subset สำหรับการนำทางฐานล้อ NOMAD และห้ามถือว่า wheel odometry มีความหมายทางกายภาพสำหรับ carrier ที่ไม่ใช่ล้อ

ไฟล์ประกอบที่ต้องตรวจในแต่ละ sequence:
- `<variant>.rawlog`
- `<variant>.gt.tum`
- `<variant>.lidar1.gt.tum`
- `<variant>.counts.json`
- `<variant>.gen.log`
- `<variant>.errors.json` (สำหรับ variant ประเภท `real`)
- `gt_200hz.tum` (ไฟล์ ground truth ที่ใช้ร่วมกันภายใน directory ของ sequence)

CSV ที่แนบเป็น **ทะเบียนคำขอระดับไฟล์** ช่อง byte count และ SHA-256 จงใจเว้นว่างไว้จนกว่าจะตรวจเทียบกับ `MANIFEST.tsv` จากต้นทาง ช่องว่างไม่ใช่ค่า 0 และไม่ใช่การอนุญาตให้ดึงไฟล์

## ขั้นตอนอนุมัติก่อนรับข้อมูล
1. อ่านเฉพาะ metadata manifest จาก revision `v2.1`
2. ตรวจ path ของทุกไฟล์ให้ตรงกันทุกตัวอักษร แล้วบันทึก byte count และ SHA-256 ตามต้นฉบับ
3. ยืนยันว่า path มีอยู่ใน revision ที่ตรึงไว้ และอยู่ภายใต้การอนุญาต CC BY 4.0 ของผู้เผยแพร่
4. คำนวณขนาดรวมจากแถวที่ตรวจแล้ว และรายงานทั้ง decimal GB และ GiB
5. ตรวจข้อความ attribution และการอ้างอิง paper พร้อมเก็บ `SHA256SUMS` ต้นฉบับ
6. ตรวจ software/toolchain dependencies แยกต่างหากตามนโยบาย commercial-use และ non-China-origin ของ PUI89
7. เสนอรายชื่อไฟล์ ขนาดรวม วัตถุประสงค์ และความเสี่ยงให้ผู้ใช้อนุมัติอย่างชัดเจน
8. ดาวน์โหลดได้หลังอนุมัติเท่านั้น และต้องตรวจ SHA-256 ก่อน extract หรือ inspect

## ข้อควบคุมการประมวลผลและการประเมิน
- จัดเป็นข้อมูลจำลองเท่านั้น ห้ามนับเป็นหลักฐานภาพ/วิดีโอจากโลกจริงหรือการทดสอบต้นแบบจริง
- แบ่ง train/validation/test โดยจัดกลุ่มตาม trajectory/world เพื่อป้องกันข้อมูลซ้ำหรือใกล้เคียงรั่วข้ามชุด และตรึง split manifest ก่อนฝึก
- เก็บ sequence, variant, source revision, checksum, transform history และ label provenance ของข้อมูลที่สร้างต่อทุกชิ้น
- ใช้ wheel odometry เฉพาะ UGV ที่ผู้เผยแพร่ระบุว่ามีความหมาย และต้องทดสอบแยกว่าค่านั้น derive จาก ground truth หรือไม่ ห้ามถือเป็น sensor truth อิสระโดยไม่ตรวจสอบ
- บันทึกข้อจำกัด sim-to-real เช่น ฉากคงที่ ข้อจำกัด geometry/material ของ simulator ไม่มี intensity และห้ามกล่าวอ้างว่าใช้ยืนยัน NOMAD ต้นแบบจริง
- เอกสารนี้ไม่อนุมัติ training, annotation, extraction, compute run, purchase หรือ deployment

## สถานะหลักฐาน
- ตัวตนแหล่งข้อมูลและ release: DOCUMENTED จาก metadata ผู้เผยแพร่
- ใบอนุญาตชุดข้อมูล: ผู้เผยแพร่ระบุ CC BY 4.0 และต้องให้ attribution
- ขนาดและ checksum รายไฟล์: NOT YET VERIFIED ในทะเบียน PUI89
- ดาวน์โหลด/ตรวจไฟล์/ติดป้ายกำกับ: ยังไม่ได้ทำ
- ฝึกโมเดล/ประเมินผล: ยังไม่ได้รัน
- ตรวจสอบ NOMAD ทางกายภาพ: ยังไม่ได้ดำเนินการ

## แหล่งอ้างอิง
- Dataset card และวิธีใช้ file manifest: https://huggingface.co/datasets/MOLAorg/MVSim-SLAM-Bench
- ดัชนีชุดข้อมูลของผู้เผยแพร่: https://w3.ual.es/~jlblanco/datasets/
- Paper: https://arxiv.org/abs/2611.35334
- เครื่องมือแยก BSD-3-Clause: https://github.com/MOLAorg/mvsim_lio_benchmark
