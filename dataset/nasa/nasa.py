import pandas as pd

def create_dataset():
    # SOLAR
    solar = {
        'Category': ['Solar']*9,
        'Name': ['MERCURY', 'VENUS', 'EARTH', 'MARS', 'JUPITER', 'SATURN', 'URANUS', 'NEPTUNE', 'PLUTO'],
        'Stellar Mass': [1.989*1e30]*9,
        'Planet Mass': [c*1e24 for c in [0.330, 4.87, 5.97, 0.642, 1898, 568, 86.8, 102, 0.0130]],
        'Orbital Radius': [c*1e9 for c in [57.9, 108.2, 149.6, 228.0, 778.5, 1432.0, 2867.0, 4515.0, 5906.4]],
        'Orbital Period': [c*24*3600 for c in [88.0, 224.7, 365.2, 687.0, 4331, 10747, 30589, 59800, 90560]],
    }
    # TRAPPIST-1
    trappist1 = {
        'Category': ['Exoplanets']*7,
        'Name': ['TRAPPIST-1 b', 'TRAPPIST-1 c', 'TRAPPIST-1 d', 'TRAPPIST-1 e', 'TRAPPIST-1 f', 'TRAPPIST-1 g', 'TRAPPIST-1 h'],
        'Stellar Mass': [1.989*1e30*0.0898]*7,
        'Planet Mass': [c*1.898*1e27 for c in [0.0027, 0.0043, 0.0013, 0.002, 0.0021, 0.0042, 0.086]],
        # 'Orbital Radius': [c*696300*1e3*0.1192 for c in [20.843, 28.549, 40.216, 52.855, 69.543, 84.591, 111.817]],
        'Orbital Radius': [c*149.6*1e9 for c in [0.01154, 0.01580, 0.02227, 0.02925, 0.03849, 0.04683, 0.06189]],
        'Orbital Period': [c*24*3600 for c in [1.510826, 2.421937, 4.049219, 6.101013, 9.207540, 12.352446, 18.772866]]
    }
    # GJ 667
    gj667= {
        'Category': ['Exoplanets']*5,
        'Name': ['GJ 667 C b', 'GJ 667 C c', 'GJ 667 C f', 'GJ 667 C e', 'GJ 667 C g'],
        'Stellar Mass': [1.989*1e30*0.33]*5,
        'Planet Mass': [c*5.97*1e24 for c in [5.6, 3.8, 2.7, 2.7, 4.6]],
        'Orbital Radius': [c*149.6*1e9 for c in [0.050431, 0.125, 0.156, 0.213, 0.549]],
        'Orbital Period': [c*24*3600 for c in [7.2030, 28.140, 39.026, 62.24, 256.2]]
    }
    # Binary stars
    binary_stars= {
        'Category': ['Binary stars']*4,
        'Name': ['J 868', 'A 961', 'HLD 114', 'BU 1115 DE'],
        'Stellar Mass': [c*1.989*1e30 for c in [0.54, 1.33, 0.88, 3.06]],
        'Planet Mass': [c*1.989*1e30 for c in [0.5, 1.41, 0.82, 1.97]],
        'Orbital Radius': [c*1.496*1e11 for c in [107.27, 38.235, 113.769, 131.352]],
        'Orbital Period': [c*365*24*60*60 for c in [1089, 143.1, 930, 675.5]]
    }
    # all the data
    nasa = {}
    for k in solar.keys():
        nasa[k] = solar[k] + trappist1[k] + gj667[k] + binary_stars[k]

    csv_path = 'dataset/nasa/nasa.csv'
    df = pd.DataFrame(data=nasa)
    df.to_csv(csv_path)

if __name__=="__main__":
    create_dataset()