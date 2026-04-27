from flask import Flask, request, jsonify
from datetime import datetime
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('kasir.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_produk TEXT NOT NULL,
            harga INTEGER NOT NULL,
            stok INTEGER NOT NULL
        )
    ''')

    conn.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal TEXT NOT NULL,
            total_harga INTEGER NOT NULL
        )
    ''')

    conn.execute('''
        CREATE TABLE IF NOT EXISTS transaction_detail (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id INTEGER,
            product_id INTEGER,
            jumlah INTEGER,
            subtotal INTEGER,
            FOREIGN KEY (transaction_id) REFERENCES transactions(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')

    conn.commit()
    conn.close()

@app.route('/')
def home():
    return "Kasir App + Database!"

# ✅ CREATE PRODUK
@app.route('/products', methods=['POST'])
def add_product():
    data = request.get_json()

    nama = data['nama_produk']
    harga = data['harga']
    stok = data['stok']

    conn = get_db_connection()
    conn.execute(
        'INSERT INTO products (nama_produk, harga, stok) VALUES (?, ?, ?)',
        (nama, harga, stok)
    )
    conn.commit()
    conn.close()

    return jsonify({'message': 'Produk berhasil ditambahkan'}), 201

# ✅ READ PRODUK
@app.route('/products', methods=['GET'])
def get_products():
    conn = get_db_connection()
    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()

    result = []
    for p in products:
        result.append({
            'id': p['id'],
            'nama_produk': p['nama_produk'],
            'harga': p['harga'],
            'stok': p['stok']
        })

    return jsonify(result)

@app.route('/products/<int:id>', methods=['PUT'])
def update_product(id):
    data = request.get_json()

    nama = data['nama_produk']
    harga = data['harga']
    stok = data['stok']

    conn = get_db_connection()
    conn.execute(
        'UPDATE products SET nama_produk=?, harga=?, stok=? WHERE id=?',
        (nama, harga, stok, id)
    )
    conn.commit()
    conn.close()

    return jsonify({'message': 'Produk berhasil diupdate'})

@app.route('/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM products WHERE id=?', (id,))
    conn.commit()
    conn.close()

    return jsonify({'message': 'Produk berhasil dihapus'})

@app.route('/transactions', methods=['POST'])
def create_transaction():
    data = request.get_json()

    if not data or 'items' not in data:
        return jsonify({'error': 'Data tidak valid'}), 400

    items = data['items']
    total = 0

    conn = get_db_connection()
    cursor = conn.cursor()

    products_data = []

    # 🔹 Validasi + hitung total
    for item in items:
        product = conn.execute(
            'SELECT * FROM products WHERE id=?',
            (item['product_id'],)
        ).fetchone()

        if not product:
            return jsonify({'error': f"Produk ID {item['product_id']} tidak ditemukan"}), 404

        if product['stok'] < item['jumlah']:
            return jsonify({'error': f"Stok tidak cukup untuk {product['nama_produk']}"}), 400

        subtotal = product['harga'] * item['jumlah']
        total += subtotal

        products_data.append({
            'product': product,
            'jumlah': item['jumlah'],
            'subtotal': subtotal
        })

    # 🔹 Simpan transaksi
    tanggal = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        'INSERT INTO transactions (tanggal, total_harga) VALUES (?, ?)',
        (tanggal, total)
    )

    transaction_id = cursor.lastrowid

    # 🔹 Simpan detail + update stok
    for item in products_data:
        cursor.execute(
            '''INSERT INTO transaction_detail 
            (transaction_id, product_id, jumlah, subtotal)
            VALUES (?, ?, ?, ?)''',
            (
                transaction_id,
                item['product']['id'],
                item['jumlah'],
                item['subtotal']
            )
        )

        conn.execute(
            'UPDATE products SET stok = stok - ? WHERE id=?',
            (item['jumlah'], item['product']['id'])
        )

    conn.commit()
    conn.close()

    return jsonify({
        'message': 'Transaksi berhasil',
        'total': total
    })

@app.route('/transactions', methods=['GET'])
def get_transactions():
    conn = get_db_connection()
    transactions = conn.execute('SELECT * FROM transactions').fetchall()
    conn.close()

    result = []
    for t in transactions:
        result.append({
            'id': t['id'],
            'tanggal': t['tanggal'],
            'total_harga': t['total_harga']
        })

    return jsonify(result)

@app.route('/transactions/<int:id>', methods=['GET'])
def get_transaction_detail(id):
    conn = get_db_connection()

    transaction = conn.execute(
        'SELECT * FROM transactions WHERE id=?',
        (id,)
    ).fetchone()

    if not transaction:
        return jsonify({'error': 'Transaksi tidak ditemukan'}), 404

    details = conn.execute('''
        SELECT td.*, p.nama_produk, p.harga
        FROM transaction_detail td
        JOIN products p ON td.product_id = p.id
        WHERE td.transaction_id = ?
    ''', (id,)).fetchall()

    conn.close()

    items = []
    for d in details:
        items.append({
            'nama_produk': d['nama_produk'],
            'harga': d['harga'],
            'jumlah': d['jumlah'],
            'subtotal': d['subtotal']
        })

    return jsonify({
        'id': transaction['id'],
        'tanggal': transaction['tanggal'],
        'total_harga': transaction['total_harga'],
        'items': items
    })


if __name__ == '__main__':
    init_db()
    app.run(debug=True)