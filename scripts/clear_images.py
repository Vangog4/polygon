IDS = [
    'shmalyai_core.product_shmalyai_svetlyak',
    'shmalyai_core.product_shmalyai_vstanka',
    'shmalyai_core.product_shmalyai_hub',
    'shmalyai_core.product_shmalyai_oko',
    'shmalyai_mrp.product_kit_start',
    'shmalyai_mrp.product_kit_dvizh',
    'shmalyai_mrp.product_kit_shturm',
    'shmalyai_mrp.product_kit_neyro',
]

print("Clearing product images...")
for xml_id in IDS:
    p = self.env.ref(xml_id, raise_if_not_found=False)
    if p:
        p.image_1920 = False
        print(f"  Image cleared for {xml_id}")

self.env.cr.commit()
print("Finished.")
