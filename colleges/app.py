#!/usr/bin/env python3
"""
Softball College Coaches Database
Local web application for browsing and searching softball coaching contacts
"""
import sqlite3
import csv
import io
import os
from flask import Flask, render_template, request, jsonify, Response

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), 'coaches.db')

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """Main page with searchable table"""
    conn = get_db()
    cursor = conn.cursor()

    # Get filter parameters
    state = request.args.get('state', '')
    division = request.args.get('division', '')
    search = request.args.get('search', '')
    has_email = request.args.get('has_email', '')

    # Build query
    query = '''
        SELECT
            s.id as school_id,
            s.state,
            s.school_name,
            s.program_name,
            s.division,
            s.conference,
            c.id as coach_id,
            c.name as coach_name,
            c.role,
            c.email,
            c.phone,
            c.twitter_handle,
            c.notes,
            c.last_verified
        FROM schools s
        LEFT JOIN coaches c ON s.id = c.school_id
        WHERE 1=1
    '''
    params = []

    if state:
        query += ' AND s.state = ?'
        params.append(state)

    if division:
        query += ' AND s.division = ?'
        params.append(division)

    if search:
        query += ' AND (s.school_name LIKE ? OR s.program_name LIKE ? OR c.name LIKE ? OR c.email LIKE ?)'
        search_param = f'%{search}%'
        params.extend([search_param, search_param, search_param, search_param])

    if has_email == 'yes':
        query += ' AND c.email IS NOT NULL'
    elif has_email == 'no':
        query += ' AND (c.email IS NULL OR c.id IS NULL)'

    query += ' ORDER BY s.state, s.division, s.school_name, c.role'

    cursor.execute(query, params)
    results = cursor.fetchall()

    # Get filter options
    cursor.execute('SELECT DISTINCT state FROM schools ORDER BY state')
    states = [row['state'] for row in cursor.fetchall()]

    cursor.execute('SELECT DISTINCT division FROM schools ORDER BY division')
    divisions = [row['division'] for row in cursor.fetchall()]

    # Get statistics
    cursor.execute('SELECT COUNT(DISTINCT id) FROM schools')
    total_schools = cursor.fetchone()[0]

    cursor.execute('SELECT COUNT(*) FROM coaches')
    total_coaches = cursor.fetchone()[0]

    cursor.execute('SELECT COUNT(*) FROM coaches WHERE email IS NOT NULL')
    coaches_with_email = cursor.fetchone()[0]

    conn.close()

    return render_template('index.html',
                         results=results,
                         states=states,
                         divisions=divisions,
                         current_state=state,
                         current_division=division,
                         current_search=search,
                         current_has_email=has_email,
                         total_schools=total_schools,
                         total_coaches=total_coaches,
                         coaches_with_email=coaches_with_email)

@app.route('/school/<int:school_id>')
def school_detail(school_id):
    """School detail page with all coaches"""
    conn = get_db()
    cursor = conn.cursor()

    # Get school info
    cursor.execute('SELECT * FROM schools WHERE id = ?', (school_id,))
    school = cursor.fetchone()

    if not school:
        return "School not found", 404

    # Get all coaches for this school
    cursor.execute('''
        SELECT * FROM coaches
        WHERE school_id = ?
        ORDER BY
            CASE role
                WHEN 'Head Coach' THEN 1
                WHEN 'Co-Head Coach' THEN 2
                WHEN 'Associate Head Coach' THEN 3
                WHEN 'Assistant Coach' THEN 4
                ELSE 5
            END
    ''', (school_id,))
    coaches = cursor.fetchall()

    conn.close()

    return render_template('school.html', school=school, coaches=coaches)

@app.route('/api/search')
def api_search():
    """JSON API for searching"""
    conn = get_db()
    cursor = conn.cursor()

    search = request.args.get('q', '')

    if len(search) < 2:
        return jsonify([])

    cursor.execute('''
        SELECT
            s.id as school_id,
            s.school_name,
            s.state,
            s.division,
            c.name as coach_name,
            c.email
        FROM schools s
        LEFT JOIN coaches c ON s.id = c.school_id
        WHERE s.school_name LIKE ? OR c.name LIKE ? OR c.email LIKE ?
        LIMIT 20
    ''', (f'%{search}%', f'%{search}%', f'%{search}%'))

    results = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return jsonify(results)

@app.route('/export')
def export_csv():
    """Export filtered results to CSV"""
    conn = get_db()
    cursor = conn.cursor()

    # Get filter parameters (same as index)
    state = request.args.get('state', '')
    division = request.args.get('division', '')
    has_email = request.args.get('has_email', '')

    # Build query
    query = '''
        SELECT
            s.state,
            s.school_name,
            s.program_name,
            s.division,
            s.conference,
            c.name as coach_name,
            c.role,
            c.email,
            c.phone,
            c.twitter_handle,
            c.notes
        FROM schools s
        LEFT JOIN coaches c ON s.id = c.school_id
        WHERE 1=1
    '''
    params = []

    if state:
        query += ' AND s.state = ?'
        params.append(state)

    if division:
        query += ' AND s.division = ?'
        params.append(division)

    if has_email == 'yes':
        query += ' AND c.email IS NOT NULL'

    query += ' ORDER BY s.state, s.division, s.school_name, c.role'

    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()

    # Create CSV
    output = io.StringIO()
    writer = csv.writer(output)

    # Header
    writer.writerow(['State', 'School', 'Program', 'Division', 'Conference',
                    'Coach Name', 'Role', 'Email', 'Phone', 'Twitter', 'Notes'])

    # Data
    for row in results:
        writer.writerow([
            row['state'],
            row['school_name'],
            row['program_name'],
            row['division'],
            row['conference'],
            row['coach_name'] or '',
            row['role'] or '',
            row['email'] or '',
            row['phone'] or '',
            row['twitter_handle'] or '',
            row['notes'] or ''
        ])

    output.seek(0)

    filename = f"softball_coaches_{state or 'all'}_{division or 'all'}.csv"

    return Response(
        output.getvalue(),
        mimetype='text/csv',
        headers={'Content-Disposition': f'attachment; filename={filename}'}
    )

@app.route('/stats')
def stats():
    """Statistics page"""
    conn = get_db()
    cursor = conn.cursor()

    # Schools by state
    cursor.execute('''
        SELECT state, COUNT(*) as count
        FROM schools
        GROUP BY state
        ORDER BY count DESC
    ''')
    by_state = cursor.fetchall()

    # Schools by division
    cursor.execute('''
        SELECT division, COUNT(*) as count
        FROM schools
        GROUP BY division
        ORDER BY
            CASE division
                WHEN 'D1' THEN 1
                WHEN 'D2' THEN 2
                WHEN 'D3' THEN 3
                WHEN 'NAIA' THEN 4
                WHEN 'JUCO' THEN 5
            END
    ''')
    by_division = cursor.fetchall()

    # Email coverage by division
    cursor.execute('''
        SELECT
            s.division,
            COUNT(DISTINCT s.id) as total_schools,
            COUNT(DISTINCT CASE WHEN c.email IS NOT NULL AND c.role = 'Head Coach' THEN s.id END) as schools_with_hc_email
        FROM schools s
        LEFT JOIN coaches c ON s.id = c.school_id
        GROUP BY s.division
        ORDER BY
            CASE s.division
                WHEN 'D1' THEN 1
                WHEN 'D2' THEN 2
                WHEN 'D3' THEN 3
                WHEN 'NAIA' THEN 4
                WHEN 'JUCO' THEN 5
            END
    ''')
    email_coverage = cursor.fetchall()

    conn.close()

    return render_template('stats.html',
                         by_state=by_state,
                         by_division=by_division,
                         email_coverage=email_coverage)

if __name__ == '__main__':
    # Check if database exists
    if not os.path.exists(DB_PATH):
        print(f"Database not found at {DB_PATH}")
        print("Run 'python init_db.py' first to create the database")
        exit(1)

    print("=" * 60)
    print("  SOFTBALL COLLEGE COACHES DATABASE")
    print("=" * 60)
    print(f"\n  Local:   http://localhost:8000")
    print(f"  Network: http://<your-ip>:8000")
    print("\n  Press Ctrl+C to stop the server")
    print("=" * 60)

    app.run(host='0.0.0.0', port=8000, debug=False)
