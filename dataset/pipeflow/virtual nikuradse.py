import numpy as np
import pandas as pd

def logistic_dose_function(x, fL, fR, m, n, xc):
    return fL + (fR - fL) / ((1 + (x / xc)**m)**n)

def smooth_pipe_friction_factor(Re):
    P1 = 64.0 / Re
    P2 = 8.3e-5 * Re**0.75
    P3 = 0.3164 * Re**(-0.25)
    P4 = 0.1537 * Re**(-0.185)
    P5 = 0.0753 * Re**(-0.136)
    
    R1, R2, R3, R4 = 2320, 3810, 70000, 2000000
    s1, s2, s3, s4 = -50, -15, -5, -2
    t1, t2, t3, t4 = 0.5, 0.5, 0.5, 0.5
    
    F0 = P1
    F1 = logistic_dose_function(Re, F0, P2, s1, t1, R1)
    F2 = logistic_dose_function(Re, F1, P3, s2, t2, R2)
    F3 = logistic_dose_function(Re, F2, P4, s3, t3, R3)
    F4 = logistic_dose_function(Re, F3, P5, s4, t4, R4)
    
    return F4

def rough_pipe_friction_factor(Re, sigma):
    # P1,j
    a1 = 0.17805185 * sigma**(-0.46785053) + 0.0098
    P1 = a1
    
    # P2,j
    a2 = 0.18954211 * sigma**(-0.51003100) + 0.011
    P2 = a2 * Re**0.002
    
    # P3,j
    a3 = 0.02166401 * sigma**(-0.30702955) + 0.0053
    b3 = 0.26827956 * sigma**(-0.28852025) + 0.015
    P3 = a3 * Re**b3
    
    # P4,j
    a4 = 0.01105244 * sigma**(0.23275646)
    b4 = 0.62935712 * sigma**(-0.2802284) - 0.191
    P4 = a4 * Re**b4
    
    # P5,j
    a5_FL = 0.00255391 * sigma**(0.8353877) - 0.022
    a5_FR = 0.92820419 * sigma**(0.03569244) - 1.0
    a5 = logistic_dose_function(sigma, a5_FL, a5_FR, -50, 0.5, 93.0)
    b5 = 7.3482780 * sigma**(-0.9643933) - 0.2032
    P5 = a5 * Re**b5
    
    R1 = 295530.05 * sigma**(0.4343343)
    R2 = 1451.4594 * sigma**(1.0337774)
    R3 = 406.33954 * sigma**(0.9943366)
    R4 = 783.39696 * sigma**(0.7534564)

    m1, m2, m3, m4 = -2, -5, -5, -5
    n1, n2, n3, n4 = 0.5, 0.5, 0.5, 0.5
    
    F0 = P1
    F1 = logistic_dose_function(Re, P2, F0, m1, n1, R1)
    F2 = logistic_dose_function(Re, P3, F1, m2, n2, R2)
    F3 = logistic_dose_function(Re, P4, F2, m3, n3, R3)
    F4 = logistic_dose_function(Re, P5, F3, m4, n4, R4)
    
    return F4

def virtual_nikuradse_friction_factor(Re, sigma):
    lambda_s = smooth_pipe_friction_factor(Re)
    lambda_r = rough_pipe_friction_factor(Re, sigma)
    R_sigma = 45.196502 * sigma**(1.2369807) + 1891.0
    m_s, n_s = -5, 0.5
    
    return logistic_dose_function(Re, lambda_s, lambda_r, m_s, n_s, R_sigma)

Re_range = np.logspace(2, 8, 100)
sigma_values = [15, 30.6, 60, 126, 252, 507]

data = []

nu = 1e-6  
d = 0.1    

for Re in Re_range:
    for sigma in sigma_values:
        epsilon = d/2 / sigma
 
        u = Re * nu / d
        
        lgRe = np.log10(Re)
        
        rkratio = (d/2) /epsilon 

        lambda_f = virtual_nikuradse_friction_factor(Re, sigma)
        
        if np.isfinite(lambda_f) and lambda_f > 0:
            # lg2lambda = log10(100 * lambda)
            lg2lambda = np.log10(100 * lambda_f)
            
            data.append({
                'u': u,
                'nu': nu,
                'd': d,
                'epsilon': epsilon,
                'lgRe': lgRe,
                'rkratio': rkratio,
                'lg2lambda': lg2lambda
            })

# for Re in Re_range:
#     u = Re * nu / d
#     lgRe = np.log10(Re)
#     epsilon = 0.0  
#     rkratio = 0.0  

#     lambda_f = smooth_pipe_friction_factor(Re)
    
#     if np.isfinite(lambda_f) and lambda_f > 0:
#         lg2lambda = np.log10(100 * lambda_f)
        
#         data.append({
#             'u': u,
#             'nu': nu,
#             'd': d,
#             'epsilon': epsilon,
#             'lgRe': lgRe,
#             'rkratio': rkratio,
#             'lg2lambda': lg2lambda
#         })

df = pd.DataFrame(data)
df = df.sort_values(['lgRe', 'rkratio'])  
df.to_csv(r'dataset\pipeflow\virtual nikuradse.csv', index=False)