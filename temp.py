# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 18:31:00 2025

@author: abdal
"""

# import numpy as np
#a = 'my name is {:s}'.format('abd')
#a = '|' + '{:^51}'.format('Hello') + '|'
#a = '{0:10} ==> {1:10d}'.format('name', 3456345)
#print(a)

# import re
#email = re.compile('\w+@\w+\.[a-z]{3}')
#text = 'To email Guido, try guido@pathon.org or guido@google.com'
#print(email.findall(text))

# text = 'To email uido, try guido@python.org or guido@gmail.com'
# email  = re.compile(r'(?P<user>[\w.]+)@(?P<domain>\w+).(?P<suffix>[a-z]{3})')
# match = email.match('guido@python.org')
# print(match.groupdict())

f = open('D:\\pythonProjects\\test\\5.text','a')
f.write('welcome again python')
f.close()