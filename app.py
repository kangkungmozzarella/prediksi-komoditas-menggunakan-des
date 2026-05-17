from flask import Flask, redirect, request, render_template, url_for, session, flash, jsonify
import json
import pickle
import os
from functools import wraps
from datetime import datetime

import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)
app.secret_key = "des-perkebunan-bireuen-secret-2025"

# ============================================================
# KONSTANTA
# ============================================================
KOMODITAS_LIST = ['Karet', 'Pala', 'Aren']
YEARS_TRAIN    = [2020, 2021, 2022, 2023]
YEARS_TEST     = [2024]
YEAR_PRED      = 2025

# ============================================================
# LOGIN REQUIRED DECORATOR
# ============================================================
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            flash('Silakan login untuk mengakses halaman ini', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ============================================================
# HELPER — LOAD FILE HASIL NOTEBOOK
# ============================================================
def load_json(filename):
    """Generic loader untuk file JSON hasil notebook"""
    path = f'flask_app/static/data/{filename}'
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f'[WARNING] File tidak ditemukan: {path}')
        return None
    except Exception as e:
        print(f'[ERROR] Gagal load {path}: {e}')
        return None


def load_pickle(filename):
    """Generic loader untuk file Pickle hasil notebook"""
    path = f'flask_app/static/models/{filename}'
    try:
        with open(path, 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        print(f'[WARNING] File tidak ditemukan: {path}')
        return None
    except Exception as e:
        print(f'[ERROR] Gagal load {path}: {e}')
        return None


def check_data_status():
    """
    Cek ketersediaan semua file hasil notebook.
    Return dict status setiap file.
    """
    files = {
        'des_summary'      : 'data/des_summary.json',
        'prediksi_results' : 'data/prediksi_results.json',
        'comparison_test'  : 'data/comparison_test.json',
        'final_results'    : 'data/final_results.json',
        'data_split'       : 'data/data_split.json',
        'full_model'       : 'models/full_results.pkl',
        'dataset_csv'      : 'data/perkebunan_bireuen_original.csv'
    }
    status = {}
    for key, path in files.items():
        status[key] = os.path.exists(f'flask_app/static/{path}')
    status['all_ready'] = all(status.values())
    return status

# ============================================================
# ROUTES — HOMEPAGE
# ============================================================
@app.route('/')
def homepage():
    """Homepage publik"""
    return render_template('index.html')

# ============================================================
# ROUTES — LOGIN / LOGOUT
# ============================================================
@app.route('/admin/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == 'admin' and password == 'admin123':
            session['username'] = username
            flash(f'Selamat datang, {username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Username atau Password salah', 'danger')

    return render_template('admin/login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah logout', 'info')
    return redirect(url_for('homepage'))

# ============================================================
# ROUTES — DASHBOARD
# ============================================================
@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard utama — load semua hasil dari notebook"""
    summary    = load_json('des_summary.json')
    comparison = load_json('comparison_test.json')
    final      = load_json('final_results.json')
    status     = check_data_status()

    # Hitung statistik ringkas untuk header cards
    best_komoditas = None
    avg_mape       = None

    if summary:
        best_komoditas = min(KOMODITAS_LIST, key=lambda k: summary[k]['MAPE'])
        avg_mape       = round(
            sum(summary[k]['MAPE'] for k in KOMODITAS_LIST) / len(KOMODITAS_LIST), 4
        )

    return render_template('dashboard/index.html',
        summary         = summary,
        comparison      = comparison,
        final           = final,
        status          = status,
        komoditas_list  = KOMODITAS_LIST,
        years_train     = YEARS_TRAIN,
        years_test      = YEARS_TEST,
        year_pred       = YEAR_PRED,
        best_komoditas  = best_komoditas,
        avg_mape        = avg_mape,
        total_komoditas = len(KOMODITAS_LIST),
        total_kecamatan = 18,
        total_records   = 270
    )

@app.route('/dataset')
@login_required
def dataset():
    """Halaman dataset perkebunan"""
    try:
        import pandas as pd
        df = pd.read_csv(
            'flask_app/static/data/perkebunan_bireuen_original.csv'
        )
        datasets = df.to_dict(orient='records')
    except Exception:
        datasets = []

    return render_template('dataset/index.html', datasets=datasets)

@app.route('/hasil-analisis')
@login_required
def hasil_analisis():
    summary    = load_json('des_summary.json')
    comparison = load_json('comparison_test.json')
    final      = load_json('final_results.json')
    return render_template('hasil-analisis/index.html',
        summary        = summary,
        comparison     = comparison,
        final          = final,
        komoditas_list = KOMODITAS_LIST,
        years_train    = YEARS_TRAIN,
        years_test     = YEARS_TEST,
        year_pred      = YEAR_PRED
    )

# ============================================================
# ROUTES — TENTANG
# ============================================================
@app.route('/tentang')
def tentang():
    return render_template('tentang/index.html')

# ============================================================
# API — PREDICT
# Tidak hitung ulang, cukup lookup dari prediksi_results.json
# ============================================================
@app.route('/api/predict', methods=['POST'])
def api_predict():
    """
    Lookup hasil prediksi dari file notebook.
    Body: { komoditas, mode }
    mode: 'auto' | 'manual'
    """
    try:
        body      = request.get_json()
        komoditas = body.get('komoditas')
        mode      = body.get('mode', 'auto')

        if komoditas not in KOMODITAS_LIST:
            return jsonify({'error': f'Komoditas tidak valid: {komoditas}'}), 400

        prediksi_results = load_json('prediksi_results.json')

        if prediksi_results is None:
            return jsonify({
                'error': 'File hasil notebook belum tersedia. '
                         'Jalankan notebook terlebih dahulu.'
            }), 503

        # Ambil hasil sesuai mode (auto/manual)
        hasil = prediksi_results.get(komoditas, {}).get(mode)

        if hasil is None:
            return jsonify({'error': f'Data {komoditas} mode {mode} tidak ditemukan'}), 404

        return jsonify(hasil)

    except Exception as e:
        print(f'[ERROR] api_predict: {e}')
        return jsonify({'error': str(e)}), 500


# ============================================================
# API — SUMMARY (untuk chart di dashboard)
# ============================================================
@app.route('/api/summary')
def api_summary():
    """Return des_summary.json langsung"""
    summary = load_json('des_summary.json')
    if summary is None:
        return jsonify({'error': 'File belum tersedia'}), 503
    return jsonify(summary)


# ============================================================
# API — COMPARISON (untuk tabel di dashboard)
# ============================================================
@app.route('/api/comparison')
def api_comparison():
    """Return comparison_test.json langsung"""
    comparison = load_json('comparison_test.json')
    if comparison is None:
        return jsonify({'error': 'File belum tersedia'}), 503
    return jsonify(comparison)


# ============================================================
# API — DATA STATUS (cek apakah notebook sudah dijalankan)
# ============================================================
@app.route('/api/status')
def api_status():
    """Cek status ketersediaan file hasil notebook"""
    return jsonify(check_data_status())

# ============================================================
# USER MANAGEMENT
# ============================================================
USERS = {
    'admin': {
        'id'       : 1,
        'nama_user': 'Administrator',
        'username' : 'admin',
        'password' : 'admin123'
    }
}

@app.route('/users')
@login_required
def users():
    return render_template('users/index.html', users=list(USERS.values()))


@app.route('/users/add', methods=['POST'])
@login_required
def users_add():
    nama_user = request.form['nama_user']
    username  = request.form['username']
    password  = request.form['password']

    if username in USERS:
        flash('Username sudah ada.', 'danger')
    else:
        new_id = max(u['id'] for u in USERS.values()) + 1
        USERS[username] = {
            'id': new_id, 'nama_user': nama_user,
            'username': username, 'password': password
        }
        flash('User berhasil ditambahkan!', 'success')

    return redirect(url_for('users'))


@app.route('/users/update', methods=['POST'])
@login_required
def users_update():
    user_id   = int(request.form['id'])
    nama_user = request.form['nama_user']
    username  = request.form['username']
    password  = request.form['password']

    old_username = next(
        (u for u, d in USERS.items() if d['id'] == user_id), None
    )

    if old_username:
        if username in USERS and username != old_username:
            flash('Username sudah ada.', 'danger')
        else:
            if username != old_username:
                del USERS[old_username]
            USERS[username] = {
                'id': user_id, 'nama_user': nama_user,
                'username': username,
                'password': password or USERS.get(
                    old_username, {}
                ).get('password', '')
            }
            if session.get('username') == old_username:
                session['username'] = username
            flash('User berhasil diupdate!', 'success')
    else:
        flash('User tidak ditemukan!', 'danger')

    return redirect(url_for('users'))


@app.route('/users/delete', methods=['POST'])
@login_required
def users_delete():
    user_id = int(request.form['id'])
    username_to_delete = next(
        (u for u, d in USERS.items() if d['id'] == user_id), None
    )

    if username_to_delete:
        if username_to_delete == session.get('username'):
            flash('Tidak dapat menghapus akun sendiri saat login.', 'danger')
        else:
            del USERS[username_to_delete]
            flash('User berhasil dihapus!', 'success')
    else:
        flash('User tidak ditemukan!', 'danger')

    return redirect(url_for('users'))

# ============================================================
# ERROR HANDLERS
# ============================================================
@app.errorhandler(404)
def not_found(error):
    return render_template('layouts/404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('layouts/500.html'), 500

# ============================================================
# CONTEXT PROCESSOR
# ============================================================
@app.context_processor
def inject_global_vars():
    return {
        'app_name'       : 'Prediksi Perkebunan Bireuen',
        'app_description': 'Sistem Prediksi Produksi Komoditas Perkebunan di Kabupaten Bireuen menggunakan Double Exponential Smoothing',
        'current_year'   : datetime.now().year,
        'is_logged_in'   : 'username' in session,
        'current_user'   : session.get('username', 'Guest'),
        'komoditas_list' : KOMODITAS_LIST
    }

# ============================================================
# MAIN
# ============================================================
if __name__ == '__main__':
    print('\n' + '='*55)
    print('  Prediksi Produksi Perkebunan — Kabupaten Bireuen')
    print('='*55)

    status = check_data_status()
    print('\nStatus file hasil notebook:')
    for key, ready in status.items():
        if key == 'all_ready':
            continue
        icon = '✅' if ready else '⚠️  BELUM ADA'
        print(f'  {icon}  {key}')

    if not status['all_ready']:
        print('\n⚠️  Beberapa file belum tersedia.')
        print('   Jalankan notebook DES_Perkebunan_Bireuen.ipynb terlebih dahulu.\n')
    else:
        print('\n✅ Semua file siap. Flask siap dijalankan.\n')

    app.run(debug=True, host='0.0.0.0', port=5000)