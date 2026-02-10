#!/usr/bin/env python3
"""
Script to add JUCO coach data researched from web searches
Data verified Feb 2026
"""
import sqlite3
import os
from datetime import date

DB_PATH = os.path.join(os.path.dirname(__file__), 'coaches.db')

# Alabama JUCO coaches - researched Feb 2026
ALABAMA_JUCO_COACHES = [
    # (school_name, coach_name, role, email, phone, twitter, notes)
    ('Wallace State Community College', 'Sallie Beth Burch', 'Head Coach',
     'sbburch@wallacestate.edu', '256-352-8000', '@WallaceStateSB',
     'Former UAB All-American, multiple ACCC championships'),

    ('Shelton State Community College', 'Kaitlin Griffin', 'Head Coach',
     'kgriffin@sheltonstate.edu', '205-391-2211', '@SheltonStateSB',
     'Playing career at AUM'),

    ('Snead State Community College', 'Tracy Grindrod', 'Head Coach',
     'tgrindrod@snead.edu', '256-840-4141', '@SneadStateSB',
     'All-time winningest coach in program history'),

    ('Gadsden State Community College', 'Ryan Clark', 'Head Coach',
     'rclark@gadsdenstate.edu', '256-549-8200', '@GadsdenStateSB',
     'New HC 2024'),

    ('Southern Union State Community College', 'Brandon Cobb', 'Head Coach',
     'bcobb@suscc.edu', '334-745-6437', '@SouthernUnionSB',
     'New HC Sept 2025'),

    ('Coastal Alabama Community College-South', 'Mallory Radwitch', 'Head Coach',
     'mradwitch@coastalalabama.edu', '251-580-2100', '@CoastalAlabamaSB',
     None),

    ('Enterprise State Community College', 'Clair Goodson', 'Head Coach',
     'cgoodson@escc.edu', '334-347-2623', '@EnterpriseSB',
     None),

    ('Bevill State Community College', 'Chris Harris', 'Head Coach',
     'charris@bscc.edu', '205-648-3271', '@BevillStateSB',
     None),

    ('Northwest-Shoals Community College', 'Angel Brown', 'Head Coach',
     'abrown@nwscc.edu', '256-331-5200', '@NWShoalsSB',
     None),

    ('Central Alabama Community College', 'Greg Shivers', 'Head Coach',
     'gshivers@cacc.edu', '256-234-6346', '@CentralAlabamaSB',
     None),

    ('Wallace Community College-Dothan', 'David Dews', 'Head Coach',
     'ddews@wallace.edu', '334-983-3521', '@WallaceDothanSB',
     None),

    ('Lurleen B. Wallace Community College', 'Natalie Erwin', 'Head Coach',
     'nerwin@lbwcc.edu', '334-881-2257', '@LBWSaints',
     'New HC 2025, NJCAA National Championship experience'),

    ('Marion Military Institute', 'Jeff Benson', 'Head Coach',
     'jbenson@marionmilitary.edu', '334-683-2306', '@MMITigers',
     None),
    ('Marion Military Institute', 'Kori Benson', 'Assistant Coach',
     None, None, None,
     None),
]

# Mississippi JUCO coaches - researched Feb 2026
MISSISSIPPI_JUCO_COACHES = [
    # (school_name, coach_name, role, email, phone, twitter, notes)
    ('Pearl River Community College', 'Christie Meeks', 'Head Coach',
     'christie.meeks@prcc.edu', '601-403-1000', '@PRCCSoftball',
     '7th season, 183-86 record'),

    ('Mississippi Gulf Coast Community College', 'David Kuhn', 'Head Coach',
     'david.kuhn@mgccc.edu', '228-897-3711', '@MGCCC_Softball',
     None),

    ('Northeast Mississippi Community College', 'Jody Long', 'Head Coach',
     'jlong@nemcc.edu', '662-720-7239', '@NEMCCSoftball',
     '22+ years, MACCC Softball Coaches Assoc president'),

    ('Copiah-Lincoln Community College', 'Meleah Howard', 'Head Coach',
     'meleah.howard@colin.edu', '601-643-8307', '@CoLinSoftball',
     '7th season, 2025 MACCC Coach of Year, 2 national championships'),

    ('East Mississippi Community College', 'Mackenzie Byrd', 'Head Coach',
     'mbyrd@eastms.edu', '601-635-6310', '@EMCCAthletics',
     '3rd season'),

    ('Itawamba Community College', 'Carson Owens', 'Head Coach',
     'cowens@iccms.edu', '662-862-8000', '@ICCSoftball',
     'Former Wallace State HC, 2024 hire'),

    ('Meridian Community College', 'Brad Grinstead', 'Head Coach',
     'bgrinstead@meridiancc.edu', '601-484-8895', '@MCCSoftball',
     None),

    ('Holmes Community College', 'Matt Hudson', 'Head Coach',
     'mhudson@holmescc.edu', '662-472-2312', '@HolmesCCSoftball',
     'New HC July 2024'),

    ('Hinds Community College', 'Mike Grzanich', 'Head Coach',
     'mike.grzanich@hindscc.edu', '601-857-3280', '@HindsSoftball',
     '16th season, 2024 MACCC Coach of Year'),

    ('Jones College', 'Tori Dew', 'Head Coach',
     'tori.dew@jcjc.edu', '601-477-4000', '@JCBobcatsSB',
     '4th HC in program history, promoted June 2023'),

    ('Coahoma Community College', 'Greg Wallace', 'Head Coach',
     'gwallace@coahomacc.edu', '662-621-4000', '@CoahomaSoftball',
     'New HC April 2025, 22 years coaching experience'),

    ('Southwest Mississippi Community College', 'Shea Johnson', 'Head Coach',
     'sjohnson@smcc.edu', '601-276-2000', '@SMCCSoftball',
     '11th season'),

    ('Northwest Mississippi Community College', 'Chelsea Bramlett', 'Head Coach',
     'chelsea.bramlett@northwestms.edu', '662-562-3200', '@NWCCSoftball',
     '7th season, 170-82 record, former MSU All-American'),

    ('Mississippi Delta Community College', 'Tre Hobbs', 'Head Coach',
     'thobbs@msdelta.edu', '662-246-6322', '@MDCCSoftball',
     '2025 Region 23 Runner Up'),

    ('East Central Community College', 'Leigh White', 'Head Coach',
     'lwhite@eccc.edu', '601-635-6310', '@ECCCSoftball',
     'Former Pearl River HC, 16 years experience'),
]

# Tennessee JUCO coaches - researched Feb 2026
TENNESSEE_JUCO_COACHES = [
    # (school_name, coach_name, role, email, phone, twitter, notes)
    ('Chattanooga State Community College', 'Blythe Golden', 'Head Coach',
     'blythe.golden@chattanoogastate.edu', '423-697-4400', '@ChattStateSB',
     '10th season, 373-107 record, 5x TCCAA Coach of Year'),

    ('Cleveland State Community College', 'Steve Jaecks', 'Head Coach',
     'sjaecks@clevelandstatecc.edu', '423-472-7141', '@CSCCSoftball',
     None),

    ('Jackson State Community College', 'Beth Barcroft', 'Head Coach',
     'bbarcroft@jscc.edu', '731-425-2604', '@JSCCSoftball',
     '2nd season'),

    ('Volunteer State Community College', 'Christian Lynn', 'Head Coach',
     'christian.lynn@volstate.edu', '615-230-3688', '@VolStateSoftball',
     None),

    ('Columbia State Community College', 'Samantha King', 'Head Coach',
     'sking@columbiastate.edu', '931-540-2722', '@CSCCSoftball',
     'Promoted Aug 2023'),

    ('Motlow State Community College', 'Janice Morey', 'Head Coach',
     'jmorey@mscc.edu', '931-393-1500', '@MotlowSoftball',
     None),

    ('Roane State Community College', 'Marty McDaniel', 'Head Coach',
     'mcdanielm@roanestate.edu', '865-354-3000', '@RoaneSoftball',
     '300+ career wins, former UT pitching coach'),

    ('Southwest Tennessee Community College', 'Keith Gentry', 'Head Coach',
     'kgentry@southwest.tn.edu', '901-333-4052', '@SWTNSoftball',
     '22nd season, 462+ wins'),

    ('Walters State Community College', 'Britney Purser', 'Head Coach',
     'britney.purser@ws.edu', '423-585-6907', '@WSCCSoftball',
     'New HC July 2024, youngest HC in college softball'),

    ('Dyersburg State Community College', 'Dusty Rhodes', 'Interim Head Coach',
     'dusty.rhodes@dscc.edu', '731-286-3200', '@DSCCSoftball',
     'Named Interim Feb 2025'),
]

# Georgia JUCO coaches - researched Feb 2026
GEORGIA_JUCO_COACHES = [
    # (school_name, coach_name, role, email, phone, twitter, notes)
    ('Abraham Baldwin Agricultural College', 'Mike Reed', 'Head Coach',
     'mreed@abac.edu', '229-391-5000', '@ABACFillies',
     'National titles 1991, 1995, 1996'),

    ('Andrew College', 'Kayla Williams', 'Head Coach',
     'kayla.williams@andrewcollege.edu', '229-732-2171', '@AndrewSoftball',
     None),

    ('Georgia Military College', 'Ashley Bunn', 'Head Coach',
     'amayhue@gmc.edu', '478-387-4900', '@GMCSoftball',
     'Since 2010, from Valdosta State'),

    ('South Georgia State College', 'Taylor Parker', 'Head Coach',
     'taylor.parker@sgsc.edu', '912-260-4200', '@SGSCSoftball',
     'New HC Sept 2025'),

    ('East Georgia State College', 'Matt Gillespie', 'Head Coach',
     'mgillespie@ega.edu', '478-289-2169', '@EGSCSoftball',
     'New HC Sept 2025'),

    ('Georgia Highlands College', 'Tanner Robertson', 'Head Coach',
     'trobertson@highlands.edu', '706-295-6300', '@GHCSoftball',
     None),

    ('Gordon State College', 'Ally Hattermann', 'Head Coach',
     'ahattermann@gordonstate.edu', '678-359-5021', '@GordonStateSB',
     'Since 1999, 600+ wins, 2x World Series'),

    ('College of Coastal Georgia', 'Mike Minick', 'Head Coach',
     'mminick@ccga.edu', '912-279-5700', '@CCGASoftball',
     '11th season, 250+ wins, 2023 Sun Conf Coach of Year'),
]

# Florida JUCO coaches - researched Feb 2026
FLORIDA_JUCO_COACHES = [
    # (school_name, coach_name, role, email, phone, twitter, notes)
    ('Chipola College', 'Kelly Brookins', 'Head Coach',
     'brookinsk@chipola.edu', '850-718-2227', '@ChipolaSoftball',
     '4th season, 94-60 record'),

    ('College of Central Florida', 'Rick Walker', 'Head Coach',
     'walkerr@cf.edu', '352-854-2322', '@CFSoftball',
     'New HC Aug 2025'),

    ('Daytona State College', 'Ben Greer', 'Head Coach',
     'benjamin.greer@daytonastate.edu', '386-506-4523', '@DSCSoftball',
     None),

    ('Eastern Florida State College', 'Andrew Zeger', 'Head Coach',
     'zegera@easternflorida.edu', '321-433-7080', '@EFSCSoftball',
     '2nd straight 30-win season'),

    ('Florida Gateway College', 'Jesus Rivera', 'Head Coach',
     'jesus.rivera@fgc.edu', '386-754-4225', '@FGCWolves',
     'New HC Aug 2025, 13 years experience'),

    ('Florida SouthWestern State College', 'Robert Iamurri', 'Head Coach',
     'robert.iamurri@fsw.edu', '239-489-9394', '@FSWSoftball',
     '3x NJCAA National Champs (2021-2023)'),

    ('Florida State College at Jacksonville', 'Sabrina Hartsell', 'Head Coach',
     'sabrina.hartsell@fscj.edu', '904-766-6752', '@FSCJSoftball',
     '3rd season, former FSCJ player'),

    ('Gulf Coast State College', 'Scot Thomas', 'Head Coach',
     'sthomas@gulfcoast.edu', '850-872-3836', '@GCSCSoftball',
     None),

    ('Hillsborough Community College', 'Elizabeth Holloman', 'Head Coach',
     'ehollomann@hccfl.edu', '813-259-6048', '@HCCSoftball',
     None),

    ('Indian River State College', 'Joe DellaRocca', 'Head Coach',
     'jdellarocca@irsc.edu', '772-462-7570', '@IRSCSoftball',
     'Succeeded Dale Atkinson (1000+ wins)'),

    ('Lake-Sumter State College', 'Jay Miller', 'Head Coach',
     'millerjay@lssc.edu', '352-365-3521', '@LSSCSoftball',
     '10th season'),

    ('Miami Dade College', 'Gina De Aguero', 'Head Coach',
     'gdeaguero@mdc.edu', '305-237-8929', '@MDCSoftball',
     'Since 2012, former MDC player'),

    ('Northwest Florida State College', 'Andy Lee', 'Head Coach',
     'leea@nwfsc.edu', '850-729-5373', '@NWFRaidersSB',
     '2025 NJCAA D1 National Champs, 7x national champ'),

    ('Pasco-Hernando State College', 'Kaci Vassallo', 'Head Coach',
     'vassallok@phsc.edu', '727-816-3300', '@PHSCSoftball',
     'New HC Fall 2025'),

    ('Pensacola State College', 'Lyndsey Angus', 'Head Coach',
     'langus@pensacolastate.edu', '850-484-1689', '@PSCSoftball',
     'Since 2016, former NPF MVP'),

    ('Polk State College', 'Kevin Lewis', 'Head Coach',
     'klewis@polk.edu', '863-297-1000', '@PolkStateSB',
     '20+ years experience'),

    ('Santa Fe College', 'Savanah Webster', 'Head Coach',
     'savanah.webster@sfcollege.edu', '352-395-5000', '@SFSaintsSB',
     '4th HC in program history'),

    ('Seminole State College', 'Abbie Millete', 'Head Coach',
     'milletea@seminolestate.edu', '407-708-4722', '@SSCRaidersSB',
     'Former SSC player'),

    ('South Florida State College', 'Carlos Falla III', 'Head Coach',
     'fallac@southflorida.edu', '863-784-7038', '@SFSCPanthersSB',
     None),

    ('St. Johns River State College', 'Joe Pound', 'Head Coach',
     'joe.pound@sjrstate.edu', '386-312-4200', '@SJRSoftball',
     None),

    ('St. Petersburg College', 'Bre Myers', 'Head Coach',
     'myers.bre@spcollege.edu', '727-341-3610', '@SPCSoftball',
     None),

    ('State College of Florida', 'Brett Sauerwein', 'Head Coach',
     'sauerweib@scf.edu', '941-752-5204', '@SCFManatees',
     'New HC 2024'),

    ('Tallahassee Community College', 'Brynn Baca', 'Head Coach',
     'brynn.baca@tsc.fl.edu', '850-201-8070', '@TSCSoftball',
     'Succeeded Patti Townsend (20 years)'),
]

def add_coaches(conn, coaches_list, state_name):
    """Add coaches to database"""
    cursor = conn.cursor()
    today = date.today().isoformat()
    added = 0
    skipped = 0
    not_found = 0

    for coach_data in coaches_list:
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
                skipped += 1
                continue

            cursor.execute('''
                INSERT INTO coaches (school_id, name, role, email, phone, twitter_handle, notes, last_verified)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (school_id, name, role, email, phone, twitter, notes, today))
            added += 1
            print(f"  Added: {name} ({role}) at {school_name}")
        else:
            print(f"  Warning: School not found: {school_name}")
            not_found += 1

    conn.commit()
    return added, skipped, not_found

def main():
    conn = sqlite3.connect(DB_PATH)

    total_added = 0
    total_skipped = 0

    # Process Alabama JUCO coaches
    if ALABAMA_JUCO_COACHES:
        print("\n=== Adding Alabama JUCO Coaches ===")
        added, skipped, not_found = add_coaches(conn, ALABAMA_JUCO_COACHES, "Alabama")
        total_added += added
        total_skipped += skipped
        print(f"  Alabama: {added} added, {skipped} skipped")

    # Process Mississippi JUCO coaches
    if MISSISSIPPI_JUCO_COACHES:
        print("\n=== Adding Mississippi JUCO Coaches ===")
        added, skipped, not_found = add_coaches(conn, MISSISSIPPI_JUCO_COACHES, "Mississippi")
        total_added += added
        total_skipped += skipped
        print(f"  Mississippi: {added} added, {skipped} skipped")

    # Process Tennessee JUCO coaches
    if TENNESSEE_JUCO_COACHES:
        print("\n=== Adding Tennessee JUCO Coaches ===")
        added, skipped, not_found = add_coaches(conn, TENNESSEE_JUCO_COACHES, "Tennessee")
        total_added += added
        total_skipped += skipped
        print(f"  Tennessee: {added} added, {skipped} skipped")

    # Process Georgia JUCO coaches
    if GEORGIA_JUCO_COACHES:
        print("\n=== Adding Georgia JUCO Coaches ===")
        added, skipped, not_found = add_coaches(conn, GEORGIA_JUCO_COACHES, "Georgia")
        total_added += added
        total_skipped += skipped
        print(f"  Georgia: {added} added, {skipped} skipped")

    # Process Florida JUCO coaches
    if FLORIDA_JUCO_COACHES:
        print("\n=== Adding Florida JUCO Coaches ===")
        added, skipped, not_found = add_coaches(conn, FLORIDA_JUCO_COACHES, "Florida")
        total_added += added
        total_skipped += skipped
        print(f"  Florida: {added} added, {skipped} skipped")

    # Print summary
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM coaches')
    total = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM coaches WHERE email IS NOT NULL')
    with_email = cursor.fetchone()[0]
    cursor.execute('''SELECT COUNT(*) FROM coaches c
                      JOIN schools s ON c.school_id = s.id
                      WHERE s.division = 'JUCO' ''')
    juco_coaches = cursor.fetchone()[0]

    print(f"\n{'='*50}")
    print(f"SUMMARY")
    print(f"{'='*50}")
    print(f"  New coaches added: {total_added}")
    print(f"  Existing skipped: {total_skipped}")
    print(f"  Total coaches in DB: {total}")
    print(f"  Coaches with email: {with_email}")
    print(f"  JUCO coaches total: {juco_coaches}")

    conn.close()

if __name__ == '__main__':
    main()
