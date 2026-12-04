## วัตถุประสงค์และขอบเขตหลักฐาน
ติดป้ายพื้นผิว สิ่งกีดขวางและ traversability สำหรับ mobile assistant สี่ล้อทรงตั้งตรง ต้องคงเอกลักษณ์แนวตั้งและล้อเล็กสี่ล้อ เอกสารนี้เป็น SPECIFIED ไม่ใช่ข้อมูลจาก prototype จริง

## งานหลัก
- `terrain`: tile, concrete, asphalt, paving, gravel, grass, wet_ground, ramp, curb, threshold, unknown
- `traversability`: traversable, caution, not_traversable, unknown

## Metadata และกฎ
บันทึกว่าเป็นหุ่นยนต์จริง กล้องที่คนถือ หุ่นยนต์แบบอื่น หรือ simulation พร้อม camera pose/height, site/session/route, ความชัน/ขอบทาง/ธรณีประตูและวิธีวัด, ขนาดสิ่งกีดขวาง, แสง/อากาศ, sensor origin และ timestamp ห้ามนับภาพกระเป๋าเดินทางหรือกล้องที่คนถือเป็นการทำงานของหุ่นยนต์สี่ล้อ แยก simulation ออกจาก real capture บันทึก traversability เมื่อมีขอบเขตความสามารถและวิธีวัดที่กำหนดแล้ว

## QC และความปลอดภัย
ตรวจ embodiment, เวลา, คุณภาพภาพ, class coverage, duplicate frame และ route leakage รายงาน simulation และ real capture แยกกัน พื้นผิวที่ไม่ทราบให้ caution/stop ไม่ใช่เดาว่าผ่านได้