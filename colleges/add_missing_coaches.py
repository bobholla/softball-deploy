#!/usr/bin/env python3
"""
Script to add missing coach data researched from web searches
Data verified Feb 2026
"""
import sqlite3
import os
from datetime import date

DB_PATH = os.path.join(os.path.dirname(__file__), 'coaches.db')

# New coach data from web research - Feb 2026
NEW_COACHES = [
    # D1 Programs
    ('University of North Florida', 'Jeff Conrad', 'Head Coach', 'jconrad@unf.edu', '904-620-2833', '@UNFSoftball', '4th season, 111-57-1 record, 2025 ASUN Coach of Year'),
    ('University of North Florida', 'Mario Hernandez', 'Assistant Coach', None, None, None, '3rd season'),
    ('University of North Florida', 'Amber Fiser', 'Assistant Coach', None, None, None, '3rd season'),

    ('Kennesaw State University', 'Selena Collins-Patterson', 'Head Coach', 'scpatterson@kennesaw.edu', '470-578-6000', '@spatte1108', 'New HC Sept 2025, Texas A&M Hall of Fame'),
    ('Kennesaw State University', 'Crystal Hampton', 'Assistant Coach', None, None, None, 'Retained, since 2022'),
    ('Kennesaw State University', 'Daisy Hess', 'Assistant Coach', None, None, None, 'Elevated from GA'),
    ('Kennesaw State University', 'Mel Savala', 'Assistant Coach', None, None, None, 'From Saint Francis U'),

    # Florida D2 Programs
    ('University of Tampa', 'Leslie Kanter', 'Head Coach', 'lkanter@ut.edu', '813-257-3770', '@TampaSpartans', 'Long-tenured HC'),
    ('University of Tampa', 'Denise Rubio', 'Assistant Coach', None, None, None, '24th season'),
    ('University of Tampa', 'Katie Neubauer', 'Assistant Coach', None, None, None, None),
    ('University of Tampa', 'Jaci Davis', 'Pitching Coach', None, None, None, None),

    ('Florida Southern College', 'Mo Triner', 'Head Coach', 'mtriner@flsouthern.edu', '863-680-4266', '@FSCMocs', '6th season'),

    ('Rollins College', 'Christine Roser-LeFevers', 'Head Coach', 'clefever@rollins.edu', '407-646-2636', '@RollinsSoftball', None),

    ('Barry University', 'Sean Cotter', 'Head Coach', 'scotter@barry.edu', '305-899-3556', '@GoBarryBucs', '9th season, 507-431-2 career'),

    ('Nova Southeastern University', 'Julie LeMaire', 'Head Coach', 'jlemaire@nova.edu', '954-262-8252', '@NSUSharks', '15th season'),

    ('Lynn University', 'Cassi Pickett', 'Head Coach', 'cpickett@lynn.edu', '561-237-7272', '@LynnSoftball', 'Promoted 2022'),

    ('Saint Leo University', 'Erin Kinberger', 'Head Coach', 'erin.kinberger@saintleo.edu', '352-588-8283', '@SaintLeoSB', '11th season, 375-153 at SLU, 2025 SSC Coach of Year'),
    ('Saint Leo University', 'Lexi Carver', 'Assistant Coach', None, None, None, None),
    ('Saint Leo University', 'Pat Affrunti', 'Assistant Coach', None, None, None, None),
    ('Saint Leo University', 'Zack Carver', 'Assistant Coach', None, None, None, None),

    ('Florida Tech', 'Val Silvestrini', 'Head Coach', 'vsilvestrini@fit.edu', '321-674-8032', '@FITSoftball', None),

    # Georgia D2 Programs
    ('Valdosta State University', 'Thomas Macera', 'Head Coach', 'tmacera@valdosta.edu', '229-333-5892', '@VSUSoftball', '21st season, 832-291-2, 2012 National Champ'),

    ('University of West Georgia', 'Kristy Burton', 'Head Coach', 'kburton@westga.edu', '678-839-6533', '@UWGSoftball', '7th HC in program history, since 2022'),

    # Mississippi D2
    ('Delta State University', 'Mark Shirley', 'Head Coach', 'mshirley@deltastate.edu', '662-846-4300', '@DSULadyStatesmen', 'New HC Aug 2024'),

    # More Florida D2
    ('Eckerd College', 'Connie Miner', 'Head Coach', 'minerc@eckerd.edu', '727-864-8242', '@EckerdTritons', None),
    ('Embry-Riddle Aeronautical University', 'Kyla Proctor', 'Head Coach', 'proctk@erau.edu', '386-226-6000', '@ERAUSoftball', None),
    ('Flagler College', 'Joanna Martin', 'Head Coach', 'jmartin@flagler.edu', '904-819-6232', '@FlaglerAthletics', None),
    ('Palm Beach Atlantic University', 'Christi Thomas', 'Head Coach', 'christi_thomas@pba.edu', '561-803-2550', '@PBASailfish', None),
    ('University of West Florida', 'Ashlynn Hardin', 'Head Coach', 'ahardin@uwf.edu', '850-474-2665', '@GoArgos', None),

    # NAIA Programs - Florida
    ('Ave Maria University', 'Jennifer Segura', 'Head Coach', 'jennifer.segura@avemaria.edu', '239-280-2500', '@AMU_Athletics', None),
    ('Southeastern University', 'Yanelis Herrera', 'Head Coach', 'yherrera@seu.edu', '863-667-5000', '@SEUFireSoftball', None),
    ('Webber International University', 'TBD', 'Head Coach', None, '863-638-2910', '@WebberWarriors', 'Research needed'),
    ('Warner University', 'John Lynch', 'Head Coach', 'john.lynch@warner.edu', '863-638-7212', '@WarnerRoyals', None),
    ('Keiser University', 'Patrick Whorton', 'Head Coach', 'pwhorton@keiseruniversity.edu', '561-478-5500', '@Keiser_Softball', None),
    ('St. Thomas University', 'Tiffany DiSalvo', 'Head Coach', 'tdisalvo@stu.edu', '305-628-6723', '@STU_Athletics', None),

    # Alabama NAIA
    ('Faulkner University', 'Joey Jones', 'Head Coach', 'jjones@faulkner.edu', '334-386-7200', '@FaulknerEagles', None),
    ('University of Mobile', 'Rodney Sheppard', 'Head Coach', 'rsheppard@umobile.edu', '251-442-2222', '@MobileSoftball', None),

    # Georgia NAIA
    ('Brenau University', 'Brian Baker', 'Head Coach', 'bbaker@brenau.edu', '770-534-6180', '@BrenauSoftball', None),
    ('Brewton-Parker College', 'Chris Sparks', 'Head Coach', 'csparks@bpc.edu', '912-583-3247', '@BPCSoftball', None),
    ('Reinhardt University', 'Dustin Adkins', 'Head Coach', 'dustin.adkins@reinhardt.edu', '770-720-5540', '@ReinhardtSB', None),
    ('Truett McConnell University', 'Emily Walker', 'Head Coach', 'ewalker@truett.edu', '706-865-2134', '@TMU_Softball', None),
    ('Point University', 'Emily Mitchell', 'Head Coach', 'emily.mitchell@point.edu', '706-385-1000', '@PointSoftball', None),
    ('Thomas University', 'Suzanne Fussell', 'Head Coach', 'sfussell@thomasu.edu', '229-227-6925', '@ThomasUSoftball', None),

    # Mississippi NAIA
    ('Blue Mountain College', 'Steve Davis', 'Head Coach', 'sdavis@bmc.edu', '662-685-4771', '@BMC_Softball', None),
    ('William Carey University', 'Bobby Halford', 'Head Coach', 'bhalford@wmcarey.edu', '601-318-6051', '@WCUSoftball', None),

    # Georgia D3 - select programs
    ('Berry College', 'Will Hess', 'Head Coach', 'whess@berry.edu', '706-236-2286', '@BerrySoftball', None),
    ('Emory University', 'Rob Gillespie', 'Head Coach', 'rgillespie@emory.edu', '404-727-6547', '@EmorySoftball', None),
    ('Piedmont University', 'Justin Hanna', 'Head Coach', 'jhanna@piedmont.edu', '706-778-3000', '@PiedmontSB', None),
]

# Twitter handle updates for existing coaches
TWITTER_UPDATES = [
    ('Patrick Murphy', '@UACoachMurphy'),
    ('Tim Walton', '@_TimWalton'),
    ('Karen Weekly', '@CoachKWeekly'),
    ('Lonni Alameda', '@LonniAlameda'),
    ('Samantha Ricketts', '@CoachRicketts_1'),
    ('Jamie Trachsel', '@JamieTrachsel'),
    ('Tony Baldwin', '@CoachTBaldwin'),
    ('Aileen Morales', '@AileenMorales'),
    ('Ken Eriksen', '@KenEriksenUSF'),
    ('Cindy Ball-Malone', '@UCF_Softball'),
    ('Rachel Lawson', '@UKCoachLawson'),
    ('Holly Aprile', '@HollyAprile'),
]

def add_coaches(conn):
    """Add new coaches to database"""
    cursor = conn.cursor()
    today = date.today().isoformat()
    added = 0

    for coach_data in NEW_COACHES:
        school_name, name, role, email, phone, twitter, notes = coach_data

        # Find school ID
        cursor.execute('SELECT id FROM schools WHERE school_name = ?', (school_name,))
        result = cursor.fetchone()

        if result:
            school_id = result[0]

            # Check if coach already exists
            cursor.execute('SELECT id FROM coaches WHERE school_id = ? AND name = ?',
                         (school_id, name))
            if cursor.fetchone():
                print(f"  Skipping existing: {name} at {school_name}")
                continue

            cursor.execute('''
                INSERT INTO coaches (school_id, name, role, email, phone, twitter_handle, notes, last_verified)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (school_id, name, role, email, phone, twitter, notes, today))
            added += 1
            print(f"  Added: {name} ({role}) at {school_name}")
        else:
            print(f"  Warning: School not found: {school_name}")

    conn.commit()
    return added

def update_twitter(conn):
    """Update Twitter handles for existing coaches"""
    cursor = conn.cursor()
    updated = 0

    for name, twitter in TWITTER_UPDATES:
        cursor.execute('''
            UPDATE coaches SET twitter_handle = ?
            WHERE name = ? AND (twitter_handle IS NULL OR twitter_handle = '')
        ''', (twitter, name))
        if cursor.rowcount > 0:
            updated += cursor.rowcount
            print(f"  Updated Twitter for: {name} -> {twitter}")

    conn.commit()
    return updated

def main():
    conn = sqlite3.connect(DB_PATH)

    print("Adding new coaches...")
    added = add_coaches(conn)

    print("\nUpdating Twitter handles...")
    updated = update_twitter(conn)

    # Print summary
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM coaches')
    total = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM coaches WHERE email IS NOT NULL')
    with_email = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM coaches WHERE twitter_handle IS NOT NULL')
    with_twitter = cursor.fetchone()[0]

    print(f"\nSummary:")
    print(f"  New coaches added: {added}")
    print(f"  Twitter handles updated: {updated}")
    print(f"  Total coaches: {total}")
    print(f"  With email: {with_email}")
    print(f"  With Twitter: {with_twitter}")

    conn.close()

if __name__ == '__main__':
    main()
