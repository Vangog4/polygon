# Verification Script
import psycopg2

DB_SETTINGS = {
    'host': '172.30.0.200',
    'port': '5432',
    'database': 'polygon_prod',
    'user': 'odoo_polygon',
    'password': 'Poly_Pass_123'
}

def verify():
    try:
        conn = psycopg2.connect(**DB_SETTINGS)
        cur = conn.cursor()
        
        cur.execute("""
            SELECT name->>'en_US', length(description_sale->>'en_US'), length(image_1920) 
            FROM product_template 
            WHERE shmalyai_device_type IS NOT NULL
        """)
        
        rows = cur.fetchall()
        print(f"{'Product':<40} | {'Desc Len':<10} | {'Img Len':<10}")
        print("-" * 65)
        for row in rows:
            print(f"{str(row[0]):<40} | {str(row[1]):<10} | {str(row[2]):<10}")
            
        cur.close()
        conn.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    verify()
