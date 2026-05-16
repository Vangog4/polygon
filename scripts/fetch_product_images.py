import requests
import psycopg2
import base64
import os

# Database connection settings
DB_SETTINGS = {
    'host': '172.30.0.200',
    'port': '5432',
    'database': 'polygon_prod',
    'user': 'odoo_polygon',
    'password': 'Poly_Pass_123'
}

# Image mapping (Product XML ID suffix -> Unsplash URL)
IMAGE_MAPPING = {
    'product_shmalyai_svetlyak': 'https://images.unsplash.com/photo-1595231712325-9fdec20d786c?auto=format&fit=crop&q=80&w=1920',
    'product_shmalyai_vstanka': 'https://images.unsplash.com/photo-1590400541360-b20343810ff6?auto=format&fit=crop&q=80&w=1920',
    'product_shmalyai_hub': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&q=80&w=1920',
    'product_shmalyai_oko': 'https://images.unsplash.com/photo-1557591953-97d84878a104?auto=format&fit=crop&q=80&w=1920',
    'product_kit_start': 'https://images.unsplash.com/photo-1599819177626-b50f9dd21c9b?auto=format&fit=crop&q=80&w=1920',
    'product_kit_dvizh': 'https://images.unsplash.com/photo-1614242242557-f64f8999818b?auto=format&fit=crop&q=80&w=1920',
    'product_kit_shturm': 'https://images.unsplash.com/photo-1579621970795-87f957f60017?auto=format&fit=crop&q=80&w=1920',
    'product_kit_neyro': 'https://images.unsplash.com/photo-1531746790731-6c087fecd05a?auto=format&fit=crop&q=80&w=1920',
}

def fetch_and_encode(url):
    print(f"Fetching: {url}")
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return base64.b64encode(response.content).decode('utf-8')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None

def generate_shell_script():
    script_lines = [
        "import base64",
        "print('Starting image update...')"
    ]
    
    for xml_id_suffix, url in IMAGE_MAPPING.items():
        xml_id = f"shmalyai_core.{xml_id_suffix}" if "kit" not in xml_id_suffix else f"shmalyai_mrp.{xml_id_suffix}"
        print(f"Fetching {url} for {xml_id}...")
        image_data = fetch_and_encode(url)
        if image_data:
            script_lines.append(f"print('Updating {xml_id}...')")
            script_lines.append(f"p = self.env.ref('{xml_id}', raise_if_not_found=False)")
            script_lines.append(f"if p: p.image_1920 = '{image_data}'")
    
    script_lines.append("self.env.cr.commit()")
    script_lines.append("print('Finished image update.')")
    
    with open('scripts/apply_images.py', 'w') as f:
        f.write('\n'.join(script_lines))
    print("Generated scripts/apply_images.py")

if __name__ == "__main__":
    # Update mapping to working IDs
    IMAGE_MAPPING = {
        'product_shmalyai_svetlyak': 'https://images.unsplash.com/photo-1599819177626-b50f9dd21c9b?w=800',
        'product_shmalyai_vstanka': 'https://images.unsplash.com/photo-1584346133934-a3afd2a33c4c?w=800',
        'product_shmalyai_hub': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=800',
        'product_shmalyai_oko': 'https://images.unsplash.com/photo-1502920917128-1aa500764cbd?w=800',
        'product_kit_start': 'https://images.unsplash.com/photo-1599819177626-b50f9dd21c9b?w=800',
        'product_kit_dvizh': 'https://images.unsplash.com/photo-1599819177626-b50f9dd21c9b?w=800',
        'product_kit_shturm': 'https://images.unsplash.com/photo-1584346133934-a3afd2a33c4c?w=800',
        'product_kit_neyro': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=800',
    }
    generate_shell_script()
