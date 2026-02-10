#!/usr/bin/env python3
"""
Database initialization script for Softball Coaches Database
Populates all schools and coaches from the PDF data
"""
import sqlite3
import os
from datetime import date

DB_PATH = os.path.join(os.path.dirname(__file__), 'coaches.db')

def create_tables(conn):
    """Create database tables"""
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schools (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            state TEXT NOT NULL,
            school_name TEXT NOT NULL,
            program_name TEXT,
            division TEXT NOT NULL,
            conference TEXT,
            athletics_url TEXT,
            UNIQUE(state, school_name)
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS coaches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            school_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            twitter_handle TEXT,
            notes TEXT,
            last_verified DATE,
            FOREIGN KEY (school_id) REFERENCES schools(id)
        )
    ''')

    cursor.execute('CREATE INDEX IF NOT EXISTS idx_schools_state ON schools(state)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_schools_division ON schools(division)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_coaches_school ON coaches(school_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_coaches_email ON coaches(email)')

    conn.commit()

# All school data from the PDF - organized by state
SCHOOLS_DATA = [
    # ALABAMA - D1 (7 schools)
    ('AL', 'University of Alabama', 'ALABAMA', 'D1', 'SEC'),
    ('AL', 'Auburn University', 'AUBURN', 'D1', 'SEC'),
    ('AL', 'UAB', 'UAB', 'D1', 'AAC'),
    ('AL', 'Jacksonville State University', 'JACKSONVILLE ST', 'D1', 'CUSA'),
    ('AL', 'Samford University', 'SAMFORD', 'D1', 'SoCon'),
    ('AL', 'Troy University', 'TROY', 'D1', 'Sun Belt'),
    ('AL', 'University of South Alabama', 'USA (SOUTH ALABAMA)', 'D1', 'Sun Belt'),

    # ALABAMA - D2 (8 schools)
    ('AL', 'Tuskegee University', 'TUSKEGEE', 'D2', 'SIAC'),
    ('AL', 'University of North Alabama', 'UNA (NORTH ALABAMA)', 'D2', 'ASUN'),
    ('AL', 'Miles College', 'MILES', 'D2', 'SIAC'),
    ('AL', 'Spring Hill College', 'SPRING HILL', 'D2', 'SSC'),
    ('AL', 'University of Montevallo', 'MONTEVALLO', 'D2', 'GSC'),
    ('AL', 'UAH (Huntsville)', 'UAH (HUNTSVILLE)', 'D2', 'GSC'),
    ('AL', 'Stillman College', 'STILLMAN', 'D2', 'SIAC'),
    ('AL', 'Talladega College', 'TALLADEGA', 'D2', 'HBCU Athletic'),

    # ALABAMA - NAIA (2 schools)
    ('AL', 'Faulkner University', 'FAULKNER', 'NAIA', 'SSAC'),
    ('AL', 'University of Mobile', 'MOBILE', 'NAIA', 'SSAC'),

    # ALABAMA - JUCO (16 schools)
    ('AL', 'Wallace State Community College', 'WALLACE STATE', 'JUCO', 'ACCC'),
    ('AL', 'Coastal Alabama Community College-South', 'COASTAL ALABAMA-SOUTH', 'JUCO', 'ACCC'),
    ('AL', 'Snead State Community College', 'SNEAD STATE', 'JUCO', 'ACCC'),
    ('AL', 'Shelton State Community College', 'SHELTON STATE', 'JUCO', 'ACCC'),
    ('AL', 'Northwest-Shoals Community College', 'NORTHWEST SHOALS', 'JUCO', 'ACCC'),
    ('AL', 'Southern Union State Community College', 'SOUTHERN UNION', 'JUCO', 'ACCC'),
    ('AL', 'Central Alabama Community College', 'CENTRAL ALABAMA', 'JUCO', 'ACCC'),
    ('AL', 'Wallace Community College-Dothan', 'WALLACE-DOTHAN', 'JUCO', 'ACCC'),
    ('AL', 'Enterprise State Community College', 'ENTERPRISE STATE', 'JUCO', 'ACCC'),
    ('AL', 'Bevill State Community College', 'BEVILL STATE', 'JUCO', 'ACCC'),
    ('AL', 'Marion Military Institute', 'MARION MILITARY', 'JUCO', 'ACCC'),
    ('AL', 'Gadsden State Community College', 'GADSDEN STATE', 'JUCO', 'ACCC'),
    ('AL', 'Lurleen B. Wallace Community College', 'LURLEEN B WALLACE', 'JUCO', 'ACCC'),
    ('AL', 'Jefferson State Community College', 'JEFFERSON STATE', 'JUCO', 'ACCC'),

    # TENNESSEE - D1 (10 schools)
    ('TN', 'University of Tennessee', 'TENNESSEE', 'D1', 'SEC'),
    ('TN', 'University of Memphis', 'MEMPHIS', 'D1', 'AAC'),
    ('TN', 'Middle Tennessee State University', 'MTSU', 'D1', 'CUSA'),
    ('TN', 'Belmont University', 'BELMONT', 'D1', 'MVC'),
    ('TN', 'Austin Peay State University', 'AUSTIN PEAY', 'D1', 'ASUN'),
    ('TN', 'University of Tennessee at Martin', 'UT MARTIN', 'D1', 'OVC'),
    ('TN', 'Tennessee Tech University', 'TN TECH', 'D1', 'OVC'),
    ('TN', 'East Tennessee State University', 'EAST TENNESSEE ST', 'D1', 'SoCon'),
    ('TN', 'Lipscomb University', 'LIPSCOMB', 'D1', 'ASUN'),
    ('TN', 'Tennessee State University', 'TENNESSEE STATE', 'D1', 'OVC'),

    # TENNESSEE - D2 (10 schools)
    ('TN', 'Carson-Newman University', 'CARSON-NEWMAN', 'D2', 'SAC'),
    ('TN', 'Christian Brothers University', 'CHRISTIAN BROTHERS', 'D2', 'GSC'),
    ('TN', 'King University', 'KING', 'D2', 'SAC'),
    ('TN', 'Lane College', 'LANE', 'D2', 'SIAC'),
    ('TN', 'Lee University', 'LEE', 'D2', 'GSC'),
    ('TN', 'LeMoyne-Owen College', 'LEMOYNE-OWEN', 'D2', 'SIAC'),
    ('TN', 'Lincoln Memorial University', 'LINCOLN MEMORIAL', 'D2', 'SAC'),
    ('TN', 'Trevecca Nazarene University', 'TREVECCA NAZARENE', 'D2', 'GSC'),
    ('TN', 'Tusculum University', 'TUSCULUM', 'D2', 'SAC'),
    ('TN', 'Union University', 'UNION', 'D2', 'GSC'),

    # TENNESSEE - NAIA (6 schools)
    ('TN', 'Bryan College', 'BRYAN', 'NAIA', 'AAC'),
    ('TN', 'Cumberland University', 'CUMBERLAND', 'NAIA', 'Mid-South'),
    ('TN', 'Freed-Hardeman University', 'FREED-HARDEMAN', 'NAIA', 'Mid-South'),
    ('TN', 'Bethel University', 'BETHEL', 'NAIA', 'Mid-South'),
    ('TN', 'Tennessee Wesleyan University', 'TN WESLEYAN', 'NAIA', 'AAC'),
    ('TN', 'Milligan University', 'MILLIGAN', 'NAIA', 'AAC'),

    # TENNESSEE - JUCO (10 schools)
    ('TN', 'Chattanooga State Community College', 'CHATTANOOGA ST', 'JUCO', 'TCCAA'),
    ('TN', 'Cleveland State Community College', 'CLEVELAND ST', 'JUCO', 'TCCAA'),
    ('TN', 'Jackson State Community College', 'JACKSON ST', 'JUCO', 'TCCAA'),
    ('TN', 'Volunteer State Community College', 'VOLUNTEER ST', 'JUCO', 'TCCAA'),
    ('TN', 'Columbia State Community College', 'COLUMBIA ST', 'JUCO', 'TCCAA'),
    ('TN', 'Motlow State Community College', 'MOTLOW ST', 'JUCO', 'TCCAA'),
    ('TN', 'Roane State Community College', 'ROANE ST', 'JUCO', 'TCCAA'),
    ('TN', 'Southwest Tennessee Community College', 'SW TN', 'JUCO', 'TCCAA'),
    ('TN', 'Walters State Community College', 'WALTERS ST', 'JUCO', 'TCCAA'),
    ('TN', 'Dyersburg State Community College', 'DYERSBURG STATE', 'JUCO', 'TCCAA'),

    # MISSISSIPPI - D1 (5 schools)
    ('MS', 'University of Mississippi', 'OLE MISS', 'D1', 'SEC'),
    ('MS', 'Mississippi State University', 'MISSISSIPPI STATE', 'D1', 'SEC'),
    ('MS', 'University of Southern Mississippi', 'SOUTHERN MISS', 'D1', 'Sun Belt'),
    ('MS', 'Jackson State University', 'JACKSON STATE', 'D1', 'SWAC'),
    ('MS', 'Alcorn State University', 'ALCORN STATE', 'D1', 'SWAC'),

    # MISSISSIPPI - D2 (2 schools)
    ('MS', 'Delta State University', 'DELTA STATE', 'D2', 'GSC'),
    ('MS', 'Mississippi College', 'MISSISSIPPI COLLEGE', 'D2', 'GSC'),

    # MISSISSIPPI - D3 (2 schools)
    ('MS', 'Belhaven University', 'BELHAVEN', 'D3', 'ASC'),
    ('MS', 'Millsaps College', 'MILLSAPS', 'D3', 'SAA'),

    # MISSISSIPPI - NAIA (2 schools)
    ('MS', 'Blue Mountain College', 'BLUE MOUNTAIN', 'NAIA', 'SSAC'),
    ('MS', 'William Carey University', 'WILLIAM CAREY', 'NAIA', 'SSAC'),

    # MISSISSIPPI - JUCO (16 schools)
    ('MS', 'Coahoma Community College', 'COAHOMA', 'JUCO', 'MACCC'),
    ('MS', 'East Central Community College', 'EAST CENTRAL', 'JUCO', 'MACCC'),
    ('MS', 'Hinds Community College', 'HINDS', 'JUCO', 'MACCC'),
    ('MS', 'Itawamba Community College', 'ITAWAMBA', 'JUCO', 'MACCC'),
    ('MS', 'Northwest Mississippi Community College', 'NORTHWEST MS', 'JUCO', 'MACCC'),
    ('MS', 'Meridian Community College', 'MERIDIAN', 'JUCO', 'MACCC'),
    ('MS', 'Mississippi Delta Community College', 'MS DELTA', 'JUCO', 'MACCC'),
    ('MS', 'Mississippi Gulf Coast Community College', 'MSGCC (GULF COAST)', 'JUCO', 'MACCC'),
    ('MS', 'Northeast Mississippi Community College', 'NORTHEAST MS', 'JUCO', 'MACCC'),
    ('MS', 'Pearl River Community College', 'PEARL RIVER', 'JUCO', 'MACCC'),
    ('MS', 'Copiah-Lincoln Community College', 'COPIAH-LINCOLN', 'JUCO', 'MACCC'),
    ('MS', 'East Mississippi Community College', 'EAST MS', 'JUCO', 'MACCC'),
    ('MS', 'Holmes Community College', 'HOLMES', 'JUCO', 'MACCC'),
    ('MS', 'Jones County Junior College', 'JONES COUNTY', 'JUCO', 'MACCC'),
    ('MS', 'Southwest Mississippi Community College', 'SOUTHWEST MS', 'JUCO', 'MACCC'),

    # GEORGIA - D1 (6 schools)
    ('GA', 'University of Georgia', 'GEORGIA', 'D1', 'SEC'),
    ('GA', 'Georgia State University', 'GEORGIA STATE', 'D1', 'Sun Belt'),
    ('GA', 'Georgia Tech', 'GEORGIA TECH', 'D1', 'ACC'),
    ('GA', 'Georgia Southern University', 'GEORGIA SOUTHERN', 'D1', 'Sun Belt'),
    ('GA', 'Kennesaw State University', 'KENNESAW STATE', 'D1', 'CUSA'),
    ('GA', 'Mercer University', 'MERCER', 'D1', 'SoCon'),

    # GEORGIA - D2 (9 schools)
    ('GA', 'Augusta University', 'AUGUSTA', 'D2', 'PBC'),
    ('GA', 'Columbus State University', 'COLUMBUS STATE', 'D2', 'PBC'),
    ('GA', 'Valdosta State University', 'VALDOSTA STATE', 'D2', 'GSC'),
    ('GA', 'University of West Georgia', 'WEST GEORGIA', 'D2', 'GSC'),
    ('GA', 'University of North Georgia', 'NORTH GEORGIA', 'D2', 'PBC'),
    ('GA', 'Young Harris College', 'YOUNG HARRIS', 'D2', 'PBC'),
    ('GA', 'Fort Valley State University', 'FORT VALLEY STATE', 'D2', 'SIAC'),
    ('GA', 'Clark Atlanta University', 'CLARK ATLANTA', 'D2', 'SIAC'),
    ('GA', 'Albany State University', 'ALBANY STATE', 'D2', 'SIAC'),

    # GEORGIA - D3 (7 schools)
    ('GA', 'Agnes Scott College', 'AGNES SCOTT', 'D3', 'USA South'),
    ('GA', 'Berry College', 'BERRY', 'D3', 'SAA'),
    ('GA', 'Covenant College', 'COVENANT', 'D3', 'USA South'),
    ('GA', 'Emory University', 'EMORY', 'D3', 'UAA'),
    ('GA', 'LaGrange College', 'LAGRANGE', 'D3', 'USA South'),
    ('GA', 'Piedmont University', 'PIEDMONT', 'D3', 'USA South'),
    ('GA', 'Wesleyan College', 'WESLEYAN', 'D3', 'USA South'),

    # GEORGIA - NAIA (6 schools)
    ('GA', 'Brenau University', 'BRENAU', 'NAIA', 'AAC'),
    ('GA', 'Brewton-Parker College', 'BREWTON PARKER', 'NAIA', 'SSAC'),
    ('GA', 'Reinhardt University', 'REINHARDT', 'NAIA', 'AAC'),
    ('GA', 'Truett McConnell University', 'TRUETT MCCONNELL', 'NAIA', 'AAC'),
    ('GA', 'Point University', 'POINT', 'NAIA', 'AAC'),
    ('GA', 'Thomas University', 'THOMAS', 'NAIA', 'Sun'),

    # GEORGIA - JUCO (8 schools)
    ('GA', 'Abraham Baldwin Agricultural College', 'ABRAHAM BALDWIN', 'JUCO', 'GCAA'),
    ('GA', 'Andrew College', 'ANDREW', 'JUCO', 'GCAA'),
    ('GA', 'Georgia Military College', 'GEORGIA MILITARY', 'JUCO', 'GCAA'),
    ('GA', 'South Georgia State College', 'SOUTH GEORGIA STATE', 'JUCO', 'GCAA'),
    ('GA', 'East Georgia State College', 'EAST GEORGIA STATE', 'JUCO', 'GCAA'),
    ('GA', 'Georgia Highlands College', 'GEORGIA HIGHLANDS', 'JUCO', 'GCAA'),
    ('GA', 'Gordon State College', 'GORDON STATE', 'JUCO', 'GCAA'),
    ('GA', 'College of Coastal Georgia', 'COLLEGE OF COASTAL GA', 'JUCO', 'GCAA'),

    # FLORIDA - D1 (12 schools)
    ('FL', 'University of Florida', 'FLORIDA', 'D1', 'SEC'),
    ('FL', 'Florida State University', 'FLORIDA STATE', 'D1', 'ACC'),
    ('FL', 'Florida International University', 'FLORIDA INTERNATIONAL', 'D1', 'CUSA'),
    ('FL', 'Florida Atlantic University', 'FLORIDA ATLANTIC', 'D1', 'AAC'),
    ('FL', 'University of Central Florida', 'CENTRAL FLORIDA', 'D1', 'Big 12'),
    ('FL', 'University of South Florida', 'SOUTH FLORIDA', 'D1', 'AAC'),
    ('FL', 'Florida A&M University', 'FLORIDA A&M', 'D1', 'SWAC'),
    ('FL', 'Bethune-Cookman University', 'BETHUNE-COOKMAN', 'D1', 'SWAC'),
    ('FL', 'Florida Gulf Coast University', 'FLORIDA GULF COAST', 'D1', 'ASUN'),
    ('FL', 'Jacksonville University', 'JACKSONVILLE', 'D1', 'ASUN'),
    ('FL', 'Stetson University', 'STETSON', 'D1', 'ASUN'),
    ('FL', 'University of North Florida', 'NORTH FLORIDA', 'D1', 'ASUN'),

    # FLORIDA - D2 (14 schools)
    ('FL', 'Barry University', 'BARRY', 'D2', 'SSC'),
    ('FL', 'Florida Tech', 'FLORIDA TECH', 'D2', 'SSC'),
    ('FL', 'Lynn University', 'LYNN', 'D2', 'SSC'),
    ('FL', 'Nova Southeastern University', 'NOVA SOUTHEASTERN', 'D2', 'SSC'),
    ('FL', 'Palm Beach Atlantic University', 'PALM BEACH ATLANTIC', 'D2', 'SSC'),
    ('FL', 'Rollins College', 'ROLLINS', 'D2', 'SSC'),
    ('FL', 'Saint Leo University', 'SAINT LEO', 'D2', 'SSC'),
    ('FL', 'University of Tampa', 'TAMPA', 'D2', 'SSC'),
    ('FL', 'Florida Southern College', 'FLORIDA SOUTHERN', 'D2', 'SSC'),
    ('FL', 'Eckerd College', 'ECKERD', 'D2', 'SSC'),
    ('FL', 'Embry-Riddle Aeronautical University', 'EMBRY-RIDDLE', 'D2', 'SSC'),
    ('FL', 'Flagler College', 'FLAGLER', 'D2', 'PBC'),
    ('FL', 'University of West Florida', 'WEST FLORIDA', 'D2', 'GSC'),
    ('FL', 'Florida Memorial University', 'FLORIDA MEMORIAL', 'D2', 'SIAC'),

    # FLORIDA - NAIA (6 schools)
    ('FL', 'Ave Maria University', 'AVE MARIA', 'NAIA', 'Sun'),
    ('FL', 'Southeastern University', 'SOUTHEASTERN', 'NAIA', 'Sun'),
    ('FL', 'Webber International University', 'WEBBER INTERNATIONAL', 'NAIA', 'Sun'),
    ('FL', 'Warner University', 'WARNER', 'NAIA', 'Sun'),
    ('FL', 'St. Thomas University', 'ST. THOMAS', 'NAIA', 'Sun'),
    ('FL', 'Keiser University', 'KEISER', 'NAIA', 'Sun'),

    # FLORIDA - JUCO (26 schools)
    ('FL', 'Chipola College', 'CHIPOLA', 'JUCO', 'Panhandle'),
    ('FL', 'College of Central Florida', 'COLLEGE OF CENTRAL FL', 'JUCO', 'FCSAA'),
    ('FL', 'Daytona State College', 'DAYTONA STATE', 'JUCO', 'FCSAA'),
    ('FL', 'Eastern Florida State College', 'EASTERN FLORIDA STATE', 'JUCO', 'FCSAA'),
    ('FL', 'Florida Gateway College', 'FLORIDA GATEWAY', 'JUCO', 'FCSAA'),
    ('FL', 'Florida SouthWestern State College', 'FLORIDA SOUTHWESTERN', 'JUCO', 'FCSAA'),
    ('FL', 'Florida State College at Jacksonville', 'FLORIDA STATE COLLEGE JVILLE', 'JUCO', 'FCSAA'),
    ('FL', 'Gulf Coast State College', 'GULF COAST STATE', 'JUCO', 'Panhandle'),
    ('FL', 'Hillsborough Community College', 'HILLSBOROUGH', 'JUCO', 'FCSAA'),
    ('FL', 'Indian River State College', 'INDIAN RIVER STATE', 'JUCO', 'FCSAA'),
    ('FL', 'Lake-Sumter State College', 'LAKE-SUMTER STATE', 'JUCO', 'FCSAA'),
    ('FL', 'Miami Dade College', 'MIAMI DADE', 'JUCO', 'FCSAA'),
    ('FL', 'Northwest Florida State College', 'NORTHWEST FLORIDA STATE', 'JUCO', 'Panhandle'),
    ('FL', 'Pasco-Hernando State College', 'PASCO-HERNANDO STATE', 'JUCO', 'FCSAA'),
    ('FL', 'Pensacola State College', 'PENSACOLA STATE', 'JUCO', 'Panhandle'),
    ('FL', 'Polk State College', 'POLK STATE', 'JUCO', 'FCSAA'),
    ('FL', 'Santa Fe College', 'SANTA FE', 'JUCO', 'FCSAA'),
    ('FL', 'Seminole State College', 'SEMINOLE STATE', 'JUCO', 'FCSAA'),
    ('FL', 'South Florida State College', 'SOUTH FLORIDA STATE', 'JUCO', 'FCSAA'),
    ('FL', 'St. Johns River State College', 'ST. JOHNS RIVER STATE', 'JUCO', 'FCSAA'),
    ('FL', 'St. Petersburg College', 'ST. PETERSBURG', 'JUCO', 'FCSAA'),
    ('FL', 'State College of Florida', 'STATE COLLEGE OF FL', 'JUCO', 'FCSAA'),
    ('FL', 'Tallahassee Community College', 'TALLAHASSEE CC', 'JUCO', 'Panhandle'),
    ('FL', 'Palm Beach State College', 'PALM BEACH STATE', 'JUCO', 'FCSAA'),
    ('FL', 'Broward College', 'BROWARD', 'JUCO', 'FCSAA'),
    ('FL', 'Valencia College', 'VALENCIA', 'JUCO', 'FCSAA'),
]

# Coach data from the PDF - verified July 2025
# Format: (school_name, coach_name, role, email, phone, twitter, notes)
COACHES_DATA = [
    # ALABAMA D1
    ('University of Alabama', 'Patrick Murphy', 'Head Coach', 'pmurphy@ia.ua.edu', '205-348-3660', '@CoachMurphyUA', '2024 NFCA Hall of Fame, 21st season'),
    ('University of Alabama', 'Adam Arbour', 'Assistant Coach', None, None, None, None),
    ('University of Alabama', 'Kayla Braud', 'Assistant Coach', None, None, '@KaylaBraud', None),
    ('University of Alabama', 'Lance McMahon', 'Pitching Coach', None, None, None, None),
    ('University of Alabama', 'Ryan Iamurri', 'Player Development', None, None, None, None),

    ('Auburn University', 'Chris Malveaux', 'Co-Head Coach', 'cmalveaux@auburn.edu', '334-844-9800', '@CoachMalveaux', None),
    ('Auburn University', 'Kate Malveaux', 'Co-Head Coach', None, None, None, None),
    ('Auburn University', 'DJ Sanders', 'Assistant Coach', None, None, None, None),
    ('Auburn University', 'Ryker Chason', 'Assistant Coach', None, None, None, None),

    ('UAB', 'Taylor Smartt', 'Head Coach', 'tsmartt@uab.edu', '205-934-0678', '@CoachSmartt', None),

    ('Jacksonville State University', 'Julie Boland', 'Head Coach', 'jboland@jsu.edu', '256-782-5917', None, 'New HC 2024'),

    ('Samford University', 'Megan Curry', 'Head Coach', 'mcurry@samford.edu', '205-726-2146', None, 'New HC, 11th in program history'),
    ('Samford University', 'Logan Calhoun', 'Assistant Coach', None, None, None, None),

    ('Troy University', 'Eric Newell', 'Head Coach', 'enewell@troy.edu', '334-670-3446', '@EricNewell_SB', None),
    ('Troy University', 'Camden Decker', 'Assistant Coach', None, None, None, None),
    ('Troy University', 'Mackenzie Puckett', 'Assistant Coach', None, None, None, None),
    ('Troy University', 'Nate Tompkins', 'Assistant Coach', None, None, None, None),

    ('University of South Alabama', 'Becky Clark', 'Head Coach', 'bclark@southalabama.edu', '251-460-6146', '@CoachBeckyClark', None),
    ('University of South Alabama', 'Hannah Campbell', 'Associate Head Coach', None, None, None, None),
    ('University of South Alabama', 'Kelly Horne', 'Assistant Coach', None, None, None, None),
    ('University of South Alabama', 'Kristina McCain', 'Associate Head Coach', None, None, None, None),

    # ALABAMA D2
    ('Tuskegee University', 'Dietrich Randle', 'Head Coach', 'drandle@tuskegee.edu', '334-727-8888', None, '2025 SIAC Coach of Year'),

    ('University of North Alabama', 'Ashley Cozart', 'Head Coach', 'acozart@una.edu', '256-765-4291', '@AshleyCozart', None),
    ('University of North Alabama', 'Hannah Shollenberger', 'Assistant Coach', None, None, None, None),
    ('University of North Alabama', 'Whitney Hawkins', 'Pitching Coach', None, None, None, None),

    ('Miles College', 'Patrick Peasant', 'Head Coach', 'ppeasant@miles.edu', '334-874-5700', None, 'SIAC conference'),
    ('Miles College', 'Christopher Brown', 'Assistant Coach', None, None, None, None),
    ('Miles College', 'Kathryn Lambert', 'Assistant Coach', None, None, None, None),

    ('Spring Hill College', 'Steve Kittrell', 'Head Coach', 'skittrell@shc.edu', '251-380-2000', None, '1000+ career wins'),

    ('University of Montevallo', 'Beth Wade', 'Head Coach', 'bwade@montevallo.edu', '205-665-6000', None, 'HC since 2020'),
    ('University of Montevallo', 'Rachael Reeves', 'Assistant Coach', None, None, None, None),

    ('UAH (Huntsville)', 'Melanie Carter', 'Head Coach', 'mcarter@uah.edu', '256-824-6000', None, 'New HC 2025'),

    ('Stillman College', 'Joel Penfield', 'Head Coach', 'jpenfield@stillman.edu', '205-366-8800', None, 'Also coaches volleyball'),

    ('Talladega College', 'Tonja Braxton', 'Head Coach', 'tbraxton@talladegacollege.edu', '256-761-6100', None, 'HBCU Athletic Conference'),

    # TENNESSEE D1
    ('University of Tennessee', 'Karen Weekly', 'Head Coach', 'kweekly@utk.edu', '865-974-0551', '@WeeklyKaren', '16 straight NCAA tournaments, 597+ wins'),

    ('University of Memphis', 'Trena Prater', 'Head Coach', 'tprater@memphis.edu', '901-678-1195', '@TrenaPrater', None),
    ('University of Memphis', 'Nerissa Myers', 'Assistant Coach', None, None, None, None),
    ('University of Memphis', 'Erin Arevalo', 'Assistant Coach', None, None, None, None),
    ('University of Memphis', 'Joy Milkowski', 'Assistant Coach', None, None, None, None),

    ('Middle Tennessee State University', 'Jeff Breeden', 'Head Coach', 'jeff.breeden@mtsu.edu', '615-898-2450', '@CoachBreeden', None),
    ('Middle Tennessee State University', 'Bryce Brentz', 'Assistant Coach', None, None, None, None),
    ('Middle Tennessee State University', 'Gretchen Mead', 'Assistant Coach', None, None, None, None),
    ('Middle Tennessee State University', 'Jackie McKenna', 'Assistant Coach', None, None, None, None),

    ('Belmont University', 'Laura Matthews', 'Head Coach', 'lmatthews@belmont.edu', '615-460-5421', None, None),
    ('Belmont University', 'Emlyn Knerem', 'Assistant Coach', None, None, None, None),
    ('Belmont University', 'Erin Kuba', 'Assistant Coach', None, None, None, None),

    ('Austin Peay State University', 'Kassie Stanfill', 'Head Coach', 'kstanfill@apsu.edu', '931-221-7561', '@KassieStanfill', 'Contract extension through 2027'),
    ('Austin Peay State University', 'Danielle Liermann', 'Assistant Coach', None, None, None, None),
    ('Austin Peay State University', 'Caleb Toshcoff', 'Assistant Coach', None, None, None, None),
    ('Austin Peay State University', 'Averie Smith', 'Director of Operations', None, None, None, None),

    ('University of Tennessee at Martin', 'Chelsea Farmer', 'Head Coach', 'cfarmer@utm.edu', '731-881-7672', None, 'UTM Hall of Fame, 2nd season HC'),
    ('University of Tennessee at Martin', 'Daniel Farmer', 'Assistant Coach', None, None, None, None),
    ('University of Tennessee at Martin', 'Maddie Bowlds', 'Assistant Coach', None, None, None, None),
    ('University of Tennessee at Martin', 'Angelina Culley', 'Volunteer Assistant', None, None, None, None),

    ('Tennessee Tech University', 'Danielle Penner', 'Head Coach', 'dpenner@tntech.edu', '931-372-3088', None, None),
    ('Tennessee Tech University', 'Jeff Thomas', 'Assistant Coach', None, None, None, None),
    ('Tennessee Tech University', 'Marc Kendrick', 'Assistant Coach', None, None, None, None),
    ('Tennessee Tech University', 'Sammi Miller', 'Assistant Coach', None, None, None, None),

    ('East Tennessee State University', 'Cheryl Milligan', 'Head Coach', 'cmilligan@etsu.edu', '423-439-4316', None, None),
    ('East Tennessee State University', 'Ashley Cook', 'Assistant Coach', None, None, None, None),
    ('East Tennessee State University', 'Rick Wagner', 'Volunteer Assistant', None, None, None, None),

    ('Lipscomb University', 'Kristin Ryman', 'Head Coach', 'kristin.ryman@lipscomb.edu', '615-966-1000', None, None),

    ('Tennessee State University', 'Genee McRath', 'Head Coach', 'gmcrath@tnstate.edu', '615-963-5871', None, None),

    # TENNESSEE D2
    ('Carson-Newman University', 'Michael Graves', 'Head Coach', 'mgraves@cn.edu', '865-471-2000', None, None),

    ('Christian Brothers University', 'Tara Wheeler', 'Head Coach', 'twheeler@cbu.edu', '901-321-3000', None, 'Memphis, Division II'),

    ('King University', 'Kyleigh Payne', 'Head Coach', 'kpayne@king.edu', '423-652-4861', None, '3rd straight regional appearance'),

    ('Lane College', 'Perry Leon Cummings', 'Head Coach', 'pcummings@lanecollege.edu', '731-426-7568', None, 'Jackson, SIAC member'),
    ('Lane College', 'Shelby Lynne Massey', 'Assistant Coach', None, None, None, None),

    ('Lee University', 'Emily Russell', 'Head Coach', 'erussell@leeuniversity.edu', '423-614-8000', None, 'Cleveland, Division II'),

    ('LeMoyne-Owen College', 'Tiara Hall', 'Head Coach', 'thall@loc.edu', '901-435-1000', None, 'Memphis, SIAC'),
    ('LeMoyne-Owen College', 'Phil Moody', 'Assistant Coach', None, None, None, None),
    ('LeMoyne-Owen College', 'Shiwanna Smith-Hall', 'Assistant Coach', None, None, None, None),

    ('Lincoln Memorial University', 'Ritchie Richardson', 'Head Coach', 'rrichardson@lmurailsplitters.com', '423-869-3611', None, '1,198-480 career record, 9th season'),
    ('Lincoln Memorial University', 'Travis Hill', 'Associate Head Coach', None, None, None, None),
    ('Lincoln Memorial University', 'Marion Goins', 'Graduate Assistant', None, None, None, None),

    ('Trevecca Nazarene University', 'Ben Tyree', 'Head Coach', 'btyree@trevecca.edu', '615-248-1200', None, '7th coach in program history, 8x Coach of Year'),
    ('Trevecca Nazarene University', 'Andrea Browning', 'Assistant Coach', None, None, None, None),
    ('Trevecca Nazarene University', 'Sarah Daws', 'Associate Head Coach', None, None, None, None),

    ('Tusculum University', 'Julie Huebner', 'Head Coach', 'jhuebner@tusculum.edu', '423-636-7300', None, '13th season, 243-212 record'),
    ('Tusculum University', 'Eric Krenz', 'Assistant Coach', None, None, None, None),

    ('Union University', 'Sydney Sturner', 'Head Coach', 'ssturner@uu.edu', '731-661-5289', None, 'Named HC May 2023'),
    ('Union University', 'Jenna Raye Ergle', 'Assistant Coach', None, None, None, None),

    # TENNESSEE NAIA
    ('Bryan College', 'Leah Thompson', 'Head Coach', 'lthompson@bryan.edu', '423-775-2041', None, 'New HC 2024, former Carson-Newman player'),

    ('Cumberland University', 'Stephanie Theall', 'Head Coach', 'stheall@cumberland.edu', '615-444-2562', None, 'Mid-South Conference'),

    ('Freed-Hardeman University', 'Todd Humphry', 'Head Coach', 'thumphry@fhu.edu', '731-989-6000', None, '25th season, Mid-South Conference'),
    ('Freed-Hardeman University', 'Kaitlynn Hunt', 'Assistant Coach', None, None, None, None),

    ('Bethel University', 'Katherine Hannagan', 'Head Coach', 'hannagank@bethelu.edu', '731-352-4084', None, 'Mid-South Conference'),
    ('Bethel University', 'Ally Silva', 'Assistant Coach', None, None, None, None),

    ('Tennessee Wesleyan University', 'Toby Brooks', 'Head Coach', 'tbrooks@tnwesleyan.edu', '423-746-5200', None, '19+ seasons, 400+ career wins'),

    ('Milligan University', 'Wes Holly', 'Head Coach', 'wholly@milligan.edu', '423-461-8700', None, '33rd year, Appalachian Athletic Conference'),
    ('Milligan University', 'Wes Holly Jr.', 'Assistant Coach', None, None, None, '8th season'),

    # TENNESSEE JUCO
    ('Chattanooga State Community College', 'Blythe Golden', 'Head Coach', 'bgolden@chattanoogastate.edu', '423-697-4400', None, '373-107 record, 10th season'),

    ('Cleveland State Community College', 'Steve Jaecks', 'Head Coach', 'sjaecks@clevelandstatecc.edu', '423-400-3103', None, 'NJCAA Region 7'),

    ('Jackson State Community College', 'Beth Barcroft', 'Head Coach', 'bbarcroft@jscc.edu', '731-424-3520', None, '2nd season, winningest since 2016-17'),

    ('Volunteer State Community College', 'Christian Lynn', 'Head Coach', 'clynn@volstate.edu', '931-484-7502', None, 'NJCAA Region 7'),

    # MISSISSIPPI D1
    ('University of Mississippi', 'Jamie Trachsel', 'Head Coach', 'jtrachsel@olemiss.edu', '662-915-7482', '@JamieTrachsel', None),

    ('Mississippi State University', 'Samantha Ricketts', 'Head Coach', 'sricketts@msstate.edu', '662-325-2532', '@CoachRicketts', None),
    ('Mississippi State University', 'Tyler Bratton', 'Associate Head Coach', None, None, None, None),
    ('Mississippi State University', 'Taryne Mowatt-McKinney', 'Assistant Coach', None, None, None, None),
    ('Mississippi State University', 'Zac Shaw', 'Assistant Coach', None, None, None, None),

    ('University of Southern Mississippi', 'Natalie Poole', 'Head Coach', 'natalie.poole@usm.edu', '601-266-5017', None, '3rd season as HC'),

    ('Jackson State University', 'Kevin Montgomery', 'Head Coach', 'kevin.montgomery@jsums.edu', '601-979-2204', None, '2024 SWAC Tournament Champions'),
    ('Jackson State University', 'Zoey Keyes', 'Assistant Coach', None, None, None, None),

    ('Alcorn State University', 'Brianna Billie', 'Head Coach', 'bbillie@alcorn.edu', '601-877-6100', None, 'New HC 2024, former Benedict College HC'),

    # GEORGIA D1
    ('University of Georgia', 'Tony Baldwin', 'Head Coach', 'tbaldwin@uga.edu', '706-542-9038', '@CoachTBaldwin', None),
    ('University of Georgia', 'J.T. D\'Amico', 'Associate Head Coach', None, None, None, None),
    ('University of Georgia', 'Chelsea Wilkinson', 'Assistant Coach', None, None, None, None),
    ('University of Georgia', 'Mike Davenport', 'Assistant Coach', None, None, None, None),

    ('Georgia State University', 'Becca Mueller', 'Head Coach', 'becca.mueller@gsu.edu', '404-413-4000', None, 'New HC 2024, formerly UCF hitting coach'),
    ('Georgia State University', 'Alexandra Preston', 'Assistant Coach', None, None, None, None),
    ('Georgia State University', 'Sophie Mooney', 'Assistant Coach', None, None, None, None),
    ('Georgia State University', 'Sydney Kuma', 'Assistant Coach', None, None, None, None),

    ('Georgia Tech', 'Aileen Morales', 'Head Coach', 'aileen.morales@athletics.gatech.edu', '404-894-5447', '@AileenMorales', '8th season, 155+ wins'),
    ('Georgia Tech', 'Erin Dixson', 'Assistant Coach/Pitching', None, None, None, None),
    ('Georgia Tech', 'Deven Boland', 'Assistant Coach/Hitting', None, None, None, None),
    ('Georgia Tech', 'Megan Hill', 'Assistant Coach/Recruiting', None, None, None, None),

    ('Georgia Southern University', 'Sharon Perkins', 'Head Coach', 'sperkins@georgiasouthern.edu', '912-478-7777', None, None),
    ('Georgia Southern University', 'Jake Sandlin', 'Assistant Coach/Hitting', None, None, None, None),
    ('Georgia Southern University', 'Mary Beth Dennison', 'Pitching Coach', None, None, None, None),
    ('Georgia Southern University', 'Kennedy Krull', 'Graduate Assistant', None, None, None, None),

    ('Mercer University', 'Lindsay Fico', 'Head Coach', 'fico_lm@mercer.edu', '478-301-2808', None, 'New assistants from Florida State'),
    ('Mercer University', 'Devyn Flaherty', 'Assistant Coach', None, None, None, None),
    ('Mercer University', 'Kalei Harding', 'Assistant Coach', None, None, None, None),
    ('Mercer University', 'Cara Parker', 'Assistant Coach', None, None, None, None),

    # FLORIDA D1
    ('University of Florida', 'Tim Walton', 'Head Coach', 'twalton@uaa.ufl.edu', '352-375-4683', '@TimWaltonUF', '2024 NFCA Hall of Fame, 21st season'),
    ('University of Florida', 'Francesca Enea', 'Assistant Coach', None, None, None, None),

    ('Florida State University', 'Lonni Alameda', 'Head Coach', 'lalameda@fsu.edu', '850-644-1616', '@FSU_Softball', '2018 National Champion, Hall of Fame'),
    ('Florida State University', 'Kaleigh Rafter', 'Assistant Coach', None, None, None, None),

    ('Florida International University', 'Mike Meyers', 'Interim Head Coach', 'mmeyers@fiu.edu', '305-348-2756', None, 'Interim HC due to Larabee medical leave'),
    ('Florida International University', 'Danielle Cassara', 'Assistant Coach', None, None, None, None),
    ('Florida International University', 'Amelia Varela', 'Assistant Coach', None, None, None, None),
    ('Florida International University', 'Kevin Shafer', 'Assistant Coach', None, None, None, None),

    ('Florida Atlantic University', 'Jordan Clark', 'Head Coach', 'jclark@fau.edu', '561-297-3000', None, '2nd HC in program history'),
    ('Florida Atlantic University', 'Katelynn de Leon', 'Assistant Coach', None, None, None, None),
    ('Florida Atlantic University', 'Shelby Petik', 'Assistant Coach', None, None, None, None),

    ('University of Central Florida', 'Cindy Ball-Malone', 'Head Coach', 'cball@ucf.edu', '407-823-2256', '@UCF_Softball', '5th straight NCAA Tournament'),
    ('University of Central Florida', 'Noah Sanders', 'Assistant Coach', None, None, None, None),
    ('University of Central Florida', 'Stacie Pestrak', 'Assistant Coach', None, None, None, None),
    ('University of Central Florida', 'Shannon Saile', 'Assistant Coach', None, None, None, None),

    ('University of South Florida', 'Ken Eriksen', 'Head Coach', 'eriksen@usf.edu', '813-974-4086', '@KenEriksenUSF', 'Hall of Fame, 1000+ wins, Olympic coach'),

    ('Florida A&M University', 'Brittany Beall', 'Head Coach', 'bbeall@famu.edu', '850-599-3200', None, 'New HC 2024, 257-77 career record'),

    ('Bethune-Cookman University', 'Laura Watten', 'Head Coach', 'lwatten@cookman.edu', '386-481-2000', None, '500+ wins, 2022 SWAC Coach of Year'),

    ('Florida Gulf Coast University', 'David Deiros', 'Head Coach', 'ddeiros@fgcu.edu', '239-590-1000', None, '800+ wins, retiring after 2025 season'),

    ('Jacksonville University', 'Erica Ayers', 'Head Coach', 'eayers@ju.edu', '904-256-7000', None, None),
    ('Jacksonville University', 'Jake Sidwell', 'Associate Head Coach', None, None, None, None),

    ('Stetson University', 'Shellie Robinson', 'Head Coach', 'srobinson@stetson.edu', '386-822-7000', None, 'DeLand native, youngest D1 coaches'),
]

def insert_schools(conn):
    """Insert all schools into database"""
    cursor = conn.cursor()
    for school in SCHOOLS_DATA:
        try:
            cursor.execute('''
                INSERT OR IGNORE INTO schools (state, school_name, program_name, division, conference)
                VALUES (?, ?, ?, ?, ?)
            ''', school)
        except Exception as e:
            print(f"Error inserting school {school[1]}: {e}")
    conn.commit()
    print(f"Inserted {len(SCHOOLS_DATA)} schools")

def insert_coaches(conn):
    """Insert all coaches into database"""
    cursor = conn.cursor()
    today = date.today().isoformat()

    for coach in COACHES_DATA:
        school_name, name, role, email, phone, twitter, notes = coach

        # Find school ID
        cursor.execute('SELECT id FROM schools WHERE school_name = ?', (school_name,))
        result = cursor.fetchone()

        if result:
            school_id = result[0]
            try:
                cursor.execute('''
                    INSERT INTO coaches (school_id, name, role, email, phone, twitter_handle, notes, last_verified)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (school_id, name, role, email, phone, twitter, notes, today))
            except Exception as e:
                print(f"Error inserting coach {name}: {e}")
        else:
            print(f"Warning: School not found for coach {name}: {school_name}")

    conn.commit()
    print(f"Inserted {len(COACHES_DATA)} coach records")

def main():
    """Initialize the database"""
    # Remove existing database
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
        print(f"Removed existing database: {DB_PATH}")

    # Create new database
    conn = sqlite3.connect(DB_PATH)
    print(f"Created new database: {DB_PATH}")

    # Create tables
    create_tables(conn)
    print("Created tables")

    # Insert data
    insert_schools(conn)
    insert_coaches(conn)

    # Print summary
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM schools')
    school_count = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM coaches')
    coach_count = cursor.fetchone()[0]
    cursor.execute('SELECT COUNT(*) FROM coaches WHERE email IS NOT NULL')
    email_count = cursor.fetchone()[0]

    print(f"\nDatabase Summary:")
    print(f"  Total Schools: {school_count}")
    print(f"  Total Coaches: {coach_count}")
    print(f"  Coaches with Email: {email_count}")

    conn.close()

if __name__ == '__main__':
    main()
