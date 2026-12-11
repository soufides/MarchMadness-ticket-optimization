# -*- coding: utf-8 -*-
"""
Created on Sat Jan 13 21:38:54 2024

@author: JOY
"""

import pulp as p


def djbc(org_coe,a=1,b=1,c=1,d=1,e=1,f=1,g=1):
    
    M = 10**6
    
    var = {}
    for i in [1,2] :
        for j in [1,9,13,15] :
                var[f"x{i}{j}"] = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound=10000 , cat = 'Integer')
        
    for i in [3,4] :
        for j in [2,9,13,15] :
                var[f"x{i}{j}"] = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound=10000 , cat = 'Integer')
                
    
    for i in [5,6] :
        for j in [3,10,13,15] :
               var[f"x{i}{j}"]  = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound=10000 , cat = 'Integer')
                
    for i in [7 , 8] :
        for j in [4,10,13,15] :
                var[f"x{i}{j}"] = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound=10000 , cat = 'Integer')
                
                
    for i in [9 , 10] :
        for j in [5,11,14,15] :
                var[f"x{i}{j}"] = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound=10000 , cat = 'Integer')
                
                
    for i in [11 ,12] :
        for j in [6,11,14,15] :
                var[f"x{i}{j}"] = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound=10000 , cat = 'Integer')
               
    for i in [13,14] :
        for j in [7,12,14,15] :
                var[f"x{i}{j}"] = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound=10000 , cat = 'Integer')
                
    for i in [15,16] :
        for j in [8,12,14,15] :
                var[f"x{i}{j}"] = p.LpVariable(f'x{i}{j}' , lowBound= 0 ,upBound= 10000 , cat = 'Integer')    
                
                
    for i in range(1,16) :
        var[f'k{i}'] = (p.LpVariable(f'k{i}' , cat= 'Binary'))
        
        
        
    for i in range(1,16) :
        var[f'yp{i}'] = p.LpVariable(f'yp{i}' , lowBound= 0 ,upBound= 10**4 )
        
    
    for i in range(1,16) :
        var[f'yn{i}'] = p.LpVariable(f'yn{i}', lowBound= 0 , upBound=  10**4 )
        
      
    #creating lp problem
    lp_problem = p.LpProblem('lp_problem' , p.LpMaximize)
        
        


    #Creating Objective Function
    
    
    
    lp_problem += sum(org_coe[f'yp{i}'] * var[f'yp{i}'] for i in range(1,16))\
                - sum(org_coe[f'yn{i}'] * var[f'yn{i}'] for i in range(1,16))\
                + org_coe['x11']*var['x11'] + org_coe['x21']*var['x21'] + org_coe['x32']*var['x32'] + org_coe['x42']*var['x42'] + org_coe['x53']*var['x53'] + org_coe['x63']*var['x63']\
                + org_coe['x74']*var['x74'] + org_coe['x84']*var['x84'] + org_coe['x95']*var['x95'] + org_coe['x105']*var['x105'] + org_coe['x116']*var['x116'] + org_coe['x126']*var['x126']\
                + org_coe['x137']*var['x137'] + org_coe['x147']*var['x147'] + org_coe['x158']*var['x158'] + org_coe['x168']*var['x168']
    
    
    
    
    k=0 
    for i in range(1 , 16) :
        k += var[f'k{i}']
    
    lp_problem += k == 3
     
        
    
    #First Series
    lp_problem += var['x32'] + var['x42'] + var['yp2'] - var['yn2'] == 10000 
    lp_problem += var['x11'] + var['x21'] + var['yp1'] - var['yn1'] == 10000
    lp_problem += var['x53'] + var['x63'] + var['yp3'] - var['yn3'] == 10000
    lp_problem += var['x74'] + var['x84'] + var['yp4'] - var['yn4'] == 10000
    lp_problem += var['x95'] + var['x105'] + var['yp5'] - var['yn5'] == 10000
    lp_problem += var['x116'] + var['x126'] + var['yp6'] - var['yn6'] == 10000
    lp_problem += var['x137'] + var['x147'] + var['yp7'] - var['yn7'] == 10000 
    lp_problem += var['x158'] + var['x168'] + var['yp8'] - var['yn8']  == 10000
    
    
    
    lp_problem += var['x19'] + var['x29'] + var['x39'] + var['x49'] + var['yp9'] - var['yn9'] == (10**4)*a
    
    
    lp_problem +=  var['x19'] <= var['x11'] + M*(1-var['k1']) 
    lp_problem +=  var['x19'] >= var['x11'] - M*(1-var['k1']) 
    lp_problem +=  var['x39'] <= var['x32'] + M*(1-var['k2']) 
    lp_problem +=  var['x39'] >= var['x32'] - M*(1-var['k2']) 
    lp_problem +=  var['x29'] <=  + M*(1-var['k1']) 
    lp_problem +=  var['x29'] >=  - M*(1-var['k1']) 
    lp_problem +=  var['x49'] <=  + M*(1-var['k2']) 
    lp_problem +=  var['x49'] >=  - M*(1-var['k2']) 
        
    lp_problem += var['x19'] <= 0.5*var['x11'] + M*var['k1']
    lp_problem += var['x19'] >= 0.5*var['x11'] - M*var['k1']
    lp_problem += var['x29'] <= 0.5*var['x21'] + M*var['k1']
    lp_problem += var['x29'] >= 0.5*var['x21'] - M*var['k1']
    lp_problem += var['x39'] <= 0.5*var['x32'] + M*var['k2']
    lp_problem += var['x39'] >= 0.5*var['x32'] - M*var['k2']
    lp_problem += var['x49'] <= 0.5*var['x42'] + M*var['k2']
    lp_problem += var['x49'] >= 0.5*var['x42'] - M*var['k2']
    
    
    lp_problem += var['x510'] + var['x610'] + var['x710'] + var['x810'] + var['yp10'] - var['yn10']  ==(10**4)*b
    
    lp_problem += var['x510'] <= var['x53'] + M*(1 - var['k3'])
    lp_problem += var['x510'] >= var['x53'] - M*(1 - var['k3'])
    lp_problem += var['x610'] <= +M*(1 - var['k3'])
    lp_problem += var['x610'] >= -M*(1 - var['k3'])
    lp_problem += var['x710'] <= var['x74'] + M*(1 - var['k4'])
    lp_problem += var['x710'] >= var['x74'] - M*(1 - var['k4'])
    lp_problem += var['x810'] <= +M*(1 - var['k4'])
    lp_problem += var['x810'] >= -M*(1 - var['k4'])
    lp_problem += var['x510'] <= 0.5*var['x53'] + M*var['k3']
    lp_problem += var['x510'] >= 0.5*var['x53'] - M*var['k3']
    lp_problem += var['x610'] <= 0.5*var['x63'] + M*var['k3']
    lp_problem += var['x610'] >= 0.5* var['x63'] - M*var['k3']
    lp_problem += var['x710'] <= 0.5*var['x74'] + M*var['k4']
    lp_problem += var['x710'] >= 0.5*var['x74'] - M*var['k4']
    lp_problem += var['x810'] <= 0.5*var['x84'] + M*var['k4']
    lp_problem += var['x810'] >= 0.5*var['x84'] - M*var['k4']
    
    
    lp_problem += var['x911'] + var['x1011'] + var['x1111'] + var['x1211'] + var['yp11'] - var['yn11']  ==(10**4)*c
    
    lp_problem += var['x911'] <= var['x95'] + M*(1 - var['k5'])
    lp_problem += var['x911'] >= var['x95'] - M*(1 - var['k5'])
    lp_problem += var['x1011'] <= +M*(1 - var['k5'])
    lp_problem += var['x1011'] >= -M*(1 - var['k5'])
    lp_problem += var['x1111'] <= var['x116'] + M*(1 - var['k6'])
    lp_problem += var['x1111'] >= var['x116'] - M*(1 - var['k6'])
    lp_problem += var['x1211'] <= +M*(1 - var['k6'])
    lp_problem += var['x1211'] >= -M*(1 - var['k6'])
    lp_problem += var['x911'] <= 0.5*var['x95'] + M*var['k5']
    lp_problem += var['x911'] >= 0.5*var['x95'] - M*var['k5']
    lp_problem += var['x1011'] <= 0.5*var['x105'] + M*var['k5']
    lp_problem += var['x1011'] >= 0.5*var['x105'] - M*var['k5']
    lp_problem += var['x1111'] <= 0.5*var['x116'] + M*var['k6']
    lp_problem += var['x1111'] >= 0.5*var['x116'] - M*var['k6']
    lp_problem += var['x1211'] <= 0.5*var['x126'] + M*var['k6']
    lp_problem += var['x1211'] >= 0.5*var['x126'] - M*var['k6']
    
    
    
    lp_problem += var['x1312'] + var['x1412'] + var['x1512'] + var['x1612'] + var['yp12'] - var['yn12'] == 10000*d
    
    lp_problem += var['x1312'] <= var['x137'] + M*(1 - var['k7'])
    lp_problem += var['x1312'] >= var['x137'] - M*(1 - var['k7'])
    lp_problem += var['x1412'] <= +M*(1 - var['k7'])
    lp_problem += var['x1412'] >= -M*(1 - var['k7'])
    lp_problem += var['x1512'] <= var['x158'] + M*(1 - var['k8'])
    lp_problem += var['x1512'] >= var['x158'] - M*(1 - var['k8'])
    lp_problem += var['x1612'] <= +M*(1 - var['k8'])
    lp_problem += var['x1612'] >= -M*(1 - var['k8'])
    lp_problem += var['x1312'] <= 0.5*var['x137'] + M*var['k7']
    lp_problem += var['x1312'] >= 0.5*var['x137'] - M*var['k7']
    lp_problem += var['x1412'] <= 0.5*var['x147'] + M*var['k7']
    lp_problem += var['x1412'] >= 0.5*var['x147'] - M*var['k7']
    lp_problem += var['x1512'] <= 0.5*var['x158'] + M*var['k8']
    lp_problem += var['x1512'] >= 0.5*var['x158'] - M*var['k8']
    lp_problem += var['x1612'] <= 0.5*var['x168'] + M*var['k8']
    lp_problem += var['x1612'] >= 0.5*var['x168'] - M*var['k8']
    
    lp_problem += var['x113'] + var['x213'] + var['x313'] + var['x413'] + var['x513'] + var['x613'] + var['x713'] + var['x813'] + var['yp13'] - var['yn13'] == (10**4)*e  
    
    lp_problem += var['x113'] <= var['x19'] + M*(1 - var['k9'])
    lp_problem += var['x113'] >= var['x19'] - M*(1 - var['k9'])
    lp_problem += var['x213'] <= var['x29'] + M*(1 - var['k9'])
    lp_problem += var['x213'] >= var['x29'] - M*(1 - var['k9'])
    lp_problem += var['x313'] <= +M*(1 - var['k9'])
    lp_problem += var['x313'] >= -M*(1 - var['k9'])
    lp_problem += var['x413'] <= +M*(1 - var['k9'])
    lp_problem += var['x413'] >= -M*(1 - var['k9'])
    lp_problem += var['x513'] <= var['x510'] + M*(1 - var['k10'])
    lp_problem += var['x513'] >= var['x510'] - M*(1 - var['k10'])
    lp_problem += var['x613'] <= var['x610'] + M*(1 - var['k10'])
    lp_problem += var['x613'] >= var['x610'] - M*(1 - var['k10'])
    lp_problem += var['x713'] <= +M*(1 - var['k10'])
    lp_problem += var['x713'] >= -M*(1 - var['k10'])
    lp_problem += var['x813'] <= +M*(1 - var['k10'])
    lp_problem += var['x813'] >= -M*(1 - var['k10'])
    lp_problem += var['x113'] <= 0.5*var['x19'] + M*var['k9']
    lp_problem += var['x113'] >= 0.5*var['x19'] - M*var['k9']
    lp_problem += var['x213'] <= 0.5*var['x29'] + M*var['k9']
    lp_problem += var['x213'] >= 0.5*var['x29'] - M*var['k9']
    lp_problem += var['x313'] <= 0.5*var['x39'] + M*var['k9']
    lp_problem += var['x313'] >= 0.5*var['x39'] - M*var['k9']
    lp_problem += var['x413'] <= 0.5*var['x49'] + M*var['k9']
    lp_problem += var['x413'] >= 0.5*var['x49'] - M*var['k9']
    lp_problem += var['x513'] <= 0.5*var['x510'] + M*var['k10']
    lp_problem += var['x513'] >= 0.5*var['x510'] - M*var['k10']
    lp_problem += var['x613'] <= 0.5*var['x610'] + M*var['k10']
    lp_problem += var['x613'] >= 0.5*var['x610'] - M*var['k10']
    lp_problem += var['x713'] >= 0.5*var['x710'] - M*var['k10']
    lp_problem += var['x813'] <= 0.5*var['x810'] + M*var['k10']
    lp_problem += var['x813'] >= 0.5*var['x810'] - M*var['k10']
    
    
    lp_problem += var['x914'] + var['x1014'] + var['x1114'] + var['x1214'] + var['x1314'] + var['x1414'] + var['x1514'] + var['x1614'] + var['yp14'] - var['yn14'] == 10000*f
    lp_problem += var['x914'] <= var['x911'] + M*(1 - var['k11'])
    lp_problem += var['x914'] >= var['x911'] - M*(1 - var['k11'])
    lp_problem += var['x1014'] <= var['x1011'] + M*(1 - var['k11'])
    lp_problem += var['x1014'] >= var['x1011'] - M*(1 - var['k11'])
    lp_problem += var['x1114'] <= +M*(1 - var['k11'])
    lp_problem += var['x1114'] >= -M*(1 - var['k11'])
    lp_problem += var['x1214'] <= +M*(1 - var['k11'])
    lp_problem += var['x1214'] >= -M*(1 - var['k11'])
    lp_problem += var['x1314'] <= var['x1312'] + M*(1 - var['k12'])
    lp_problem += var['x1314'] >= var['x1312'] - M*(1 - var['k12'])
    lp_problem += var['x1414'] <= var['x1412'] + M*(1 - var['k12'])
    lp_problem += var['x1414'] >= var['x1412'] - M*(1 - var['k12'])
    lp_problem += var['x1514'] <= +M*(1 - var['k12'])
    lp_problem += var['x1514'] >= -M*(1 - var['k12'])
    lp_problem += var['x1614'] <= +M*(1 - var['k12'])
    lp_problem += var['x1614'] >= -M*(1 - var['k12'])
    lp_problem += var['x914'] <=  0.5*var['x911']+ M*var['k11']
    lp_problem += var['x914'] >=  0.5*var['x911']- M*var['k11']
    lp_problem += var['x1014'] <= 0.5*var['x1011'] + M*var['k11']
    lp_problem += var['x1014'] >= 0.5*var['x1011'] - M*var['k11']
    lp_problem += var['x1114'] <= 0.5*var['x1111'] + M*var['k11']
    lp_problem += var['x1114'] >= 0.5*var['x1111'] - M*var['k11']
    lp_problem += var['x1214'] <= 0.5*var['x1211'] + M*var['k11']
    lp_problem += var['x1214'] >= 0.5*var['x1211'] - M*var['k11']
    lp_problem += var['x1314'] <= 0.5*var['x1312'] + M*var['k12']
    lp_problem += var['x1314'] >= 0.5*var['x1312'] - M*var['k12']
    lp_problem += var['x1414'] <= 0.5*var['x1412'] + M*var['k12']
    lp_problem += var['x1414'] >= 0.5*var['x1412'] - M*var['k12']
    lp_problem += var['x1514'] <= 0.5*var['x1512'] + M*var['k12']
    lp_problem += var['x1514'] >= 0.5*var['x1512'] - M*var['k12']
    lp_problem += var['x1614'] <= 0.5*var['x1612'] + M*var['k12']
    lp_problem += var['x1614'] >= 0.5*var['x1612'] - M*var['k12']
    
    
    lp_problem += var['x115'] + var['x215'] + var['x315'] + var['x415'] + var['x515'] + var['x615'] + var['x715'] + var['x815'] + var['x915'] + var['x1015'] + var['x1115'] + var['x1215'] + var['x1315'] + var['x1415'] + var['x1515'] + var['x1615'] + var['yp15'] - var['yn15'] == (10**4)*g   
    
    lp_problem += var['x115'] <= var['x113'] + M*(1 - var['k13'])
    lp_problem += var['x115'] >= var['x113'] - M*(1 - var['k13'])
    lp_problem += var['x215'] <= var['x213'] + M*(1 - var['k13'])
    lp_problem += var['x215'] >= var['x213'] - M*(1 - var['k13'])
    lp_problem += var['x315'] <= var['x313'] + M*(1 - var['k13'])
    lp_problem += var['x315'] >= var['x313'] - M*(1 - var['k13'])
    lp_problem += var['x415'] <= var['x413'] + M*(1 - var['k13'])
    lp_problem += var['x415'] >= var['x413'] - M*(1 - var['k13'])
    lp_problem += var['x515'] <= +M*(1 - var['k13'])
    lp_problem += var['x515'] >= -M*(1 - var['k13'])
    lp_problem += var['x615'] <= +M*(1 - var['k13'])
    lp_problem += var['x615'] >= -M*(1 - var['k13'])
    lp_problem += var['x715'] <= +M*(1 - var['k13'])
    lp_problem += var['x715'] >= -M*(1 - var['k13'])
    lp_problem += var['x815'] <= +M*(1 - var['k13'])
    lp_problem += var['x815'] >= -M*(1 - var['k13'])
    lp_problem += var['x915'] <= var['x914'] + M*(1 - var['k14'])
    lp_problem += var['x915'] >= var['x914'] - M*(1 - var['k14'])
    lp_problem += var['x1015'] <= var['x1014'] + M*(1 - var['k14'])
    lp_problem += var['x1015'] >= var['x1014'] - M*(1 - var['k14'])
    lp_problem += var['x1115'] <= var['x1114'] + M*(1 - var['k14'])
    lp_problem += var['x1115'] >= var['x1114'] - M*(1 - var['k14'])
    lp_problem += var['x1215'] <= var['x1214'] + M*(1 - var['k14'])
    lp_problem += var['x1215'] >= var['x1214'] - M*(1 - var['k14'])
    lp_problem += var['x1315'] <= +M*(1 - var['k14'])
    lp_problem += var['x1315'] >= -M*(1 - var['k14'])
    lp_problem += var['x1415'] <= +M*(1 - var['k14'])
    lp_problem += var['x1415'] >= -M*(1 - var['k14'])
    lp_problem += var['x1515'] <= +M*(1 - var['k14'])
    lp_problem += var['x1515'] >= -M*(1 - var['k14'])
    lp_problem += var['x1615'] <= +M*(1 - var['k14'])
    lp_problem += var['x1615'] >= -M*(1 - var['k14'])
    lp_problem += var['x115'] <= 0.5*var['x113'] + M*var['k13']
    lp_problem += var['x115'] >= 0.5*var['x113'] - M*var['k13']
    lp_problem += var['x215'] <= 0.5*var['x213'] + M*var['k13']
    lp_problem += var['x215'] >= 0.5*var['x213'] - M*var['k13']
    lp_problem += var['x315'] <= 0.5*var['x313'] + M*var['k13']
    lp_problem += var['x315'] >= 0.5*var['x313'] - M*var['k13']
    lp_problem += var['x415'] <= 0.5*var['x413'] + M*var['k13']
    lp_problem += var['x415'] >= 0.5*var['x413'] - M*var['k13']
    lp_problem += var['x515'] <= 0.5*var['x513'] + M*var['k13']
    lp_problem += var['x515'] >= 0.5*var['x513'] - M*var['k13']
    lp_problem += var['x615'] <= 0.5*var['x613'] + M*var['k13']
    lp_problem += var['x615'] >= 0.5*var['x613'] - M*var['k13']
    lp_problem += var['x715'] <= 0.5*var['x713'] + M*var['k13']
    lp_problem += var['x715'] >= 0.5*var['x713'] - M*var['k13']
    lp_problem += var['x815'] <= 0.5*var['x813'] + M*var['k13']
    lp_problem += var['x815'] >= 0.5*var['x813'] - M*var['k13']
    lp_problem += var['x915'] <= 0.5*var['x914'] + M*var['k14']
    lp_problem += var['x915'] >= 0.5*var['x914'] - M*var['k14']
    lp_problem += var['x1015'] <= 0.5*var['x1014'] + M*var['k14']
    lp_problem += var['x1015'] >= 0.5*var['x1014'] - M*var['k14']
    lp_problem += var['x1115'] <= 0.5*var['x1114'] + M*var['k14']
    lp_problem += var['x1115'] >= 0.5*var['x1114'] - M*var['k14']
    lp_problem += var['x1215'] <= 0.5*var['x1214'] + M*var['k14']
    lp_problem += var['x1215'] >= 0.5*var['x1214'] - M*var['k14']
    lp_problem += var['x1315'] <= 0.5*var['x1314'] + M*var['k14']
    lp_problem += var['x1315'] >= 0.5*var['x1314'] - M*var['k14']
    lp_problem += var['x1415'] <= 0.5*var['x1414'] + M*var['k14']
    lp_problem += var['x1415'] >= 0.5*var['x1414'] - M*var['k14']
    lp_problem += var['x1515'] <= 0.5*var['x1514'] + M*var['k14']
    lp_problem += var['x1515'] >= 0.5*var['x1514'] - M*var['k14']
    lp_problem += var['x1615'] <= 0.5*var['x1614'] + M*var['k14']
    lp_problem += var['x1615'] >= 0.5*var['x1614'] - M*var['k14']
    lp_problem.solve()
    non_zero_vars = {var: var.varValue for var in lp_problem.variables() if var.varValue != 0}
    
    return non_zero_vars
    
# solving lp problem
org_coe = {'x11': 40 ,'x21': 20 ,'x32': 20, 'x42': 40 ,'x53': 60 ,'x63': 50 ,'x74': 80 ,\
               'x84': 20 , 'x95': 50 ,'x105': 30, 'x116': 40 ,'x126': 30 ,'x137': 70 , 'x147' : 20,\
               'x158': 60 , 'x168':20 }
    
for i in range(1,9) :
        org_coe[f'yp{i}'] = 10
        org_coe[f'yn{i}'] = 20
    
    
for i in range(9,13) :
        org_coe[f'yp{i}'] = 20
        org_coe[f'yn{i}'] = 40
    
for i in range(13,15) :
        org_coe[f'yp{i}'] = 30
        org_coe[f'yn{i}'] = 60 
        
for i in range(15,16) :
        org_coe[f'yp{i}'] = 40
        org_coe[f'yn{i}'] = 80 
    
    
org = djbc(org_coe)
#print(djbc(org_coe))


for i in org_coe.keys():
    for j in range(0, 20):

        x=org_coe[i]
        org_coe[i] = org_coe[i]*((100+j)/100)
        #print(org_coe)
        non_zero_vars = djbc(org_coe)
        #print(non_zero_vars)
        #print(i,org_coe[i])
        if  list(non_zero_vars.keys()) != list(org.keys()) :
            #print(org)
            print(j , i,org_coe[i])
            #print(non_zero_vars)
            org_coe[i] = x
            break
           

        org_coe[i] = x
    for j in range(0, 20):
    
        x=org_coe[i]
        org_coe[i] = org_coe[i]*((100-j)/100)
        
        non_zero_vars = djbc(org_coe)
        #print(non_zero_vars)
        #print(i,org_coe[i])
        if  list(non_zero_vars.keys()) != list(org.keys()) :
            #print(org)
            print(-j , i ,org_coe[i])
            #print(non_zero_vars)
            org_coe[i] = x
            break
          

        org_coe[i] = x


for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,a=((100+i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('a' , -i,((100+i)/100))
        #print(non_zero_vars)
        break
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,a=((100-i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('a' , -i,((100-i)/100))
        #print(non_zero_vars)
        break
    
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,b=((100+i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('b' , i,((100+i)/100))
        #print(non_zero_vars)
        break
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,b=((100-i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('b' , -i,((100-i)/100))
        #print(non_zero_vars)
        break
    
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,c=((100+i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('c' , i,((100+i)/100))
        #print(non_zero_vars)
        break
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,c=((100-i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('c' , -i,((100-i)/100))
        #print(non_zero_vars)
        break

for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,d=((100+i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('d' , i,((100+i)/100))
        #print(non_zero_vars)
        break
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,d=((100-i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('d' , -i,((100-i)/100))
        #print(non_zero_vars)
        break
    
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,e=((100+i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('e' , i,((100+i)/100))
        #print(non_zero_vars)
        break
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,e=((100-i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('e' , -i,((100-i)/100))
        #print(non_zero_vars)
        break

for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,f=((100+i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('f' , i,((100+i)/100))
        #print(non_zero_vars)
        break
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,f=((100-i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('f' , -i,((100-i)/100))
        #print(non_zero_vars)
        break
   
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,g=((100+i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('g' , i,((100+i)/100))
        #print(non_zero_vars)
        break
for i in range(0, 20):

    #print(org_coe)
    non_zero_vars = djbc(org_coe,g=((100-i)/100))
    #print(non_zero_vars)
    #print(i,org_coe[i])
    if  list(non_zero_vars.keys()) != list(org.keys()) :
        #print(org)
        print('g' , -i,((100-i)/100))
        #print(non_zero_vars)
        break
    
#%%
