

help(list)

help(tuple)


# binary , octa, hex, 

bin(15)     # 2
'0b1111'



bin(25)
'0b11001'


bin(5)
'0b101'


oct(15)     # 8
'0o17'


hex(15)       #
'0xf'


# swaping values using different methods


#with temporary variable
aa1 = 6
bb1 = 5
temp = aa1
aa1 = bb1
bb1 = temp
print(aa1)
print(bb1)


# swaping values without using third variable
aa = 4
bb = 6
aa = aa + bb  # 10
bb = aa - bb  # 10 - 6 => 4
aa = aa - bb    # 10 - 4 => 6
print(aa)
print(bb)
