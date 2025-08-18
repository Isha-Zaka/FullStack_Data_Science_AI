np.arange((10+10j))


array([0.+0.j, 1.+0.j, 2.+0.j, 3.+0.j, 4.+0.j, 5.+0.j, 6.+0.j, 7.+0.j,
       8.+0.j, 9.+0.j])


np.linspace(0+0j, 4+4j, 5)
array([0.+0.j, 1.+1.j, 2.+2.j, 3.+3.j, 4.+4.j])


np.arange(10 , dtype=complex)
array([0.+0.j, 1.+0.j, 2.+0.j, 3.+0.j, 4.+0.j, 5.+0.j, 6.+0.j, 7.+0.j,
       8.+0.j, 9.+0.j])


np.arange((5+5j))
array([0.+0.j, 1.+0.j, 2.+0.j, 3.+0.j, 4.+0.j])


np.zeros(3)
array([0., 0., 0.])


np.zeros((2,2), dtype=int)
array([[0, 0],
       [0, 0]])



zero = np.zeros((2,2))
print(zero)
[[0. 0.]
 [0. 0.]]

print(type(zero))
<class 'numpy.ndarray'>



np.zeros((2,2))
array([[0., 0.],
       [0., 0.]])



np.zeros([3,3])
array([[0., 0., 0.],
       [0., 0., 0.],
       [0., 0., 0.]])



n=(2,3)
print(np.zeros(n , dtype=int))
[[0 0 0]
 [0 0 0]]


n=(2,3)
print(np.zeros(n , dtype=int))
[[0 0 0]
 [0 0 0]]



arr3d = np.ones((2, 3, 4))   # 2 blocks, each 3x4
print(arr3d)

[[[1. 1. 1. 1.]
  [1. 1. 1. 1.]
  [1. 1. 1. 1.]]

 [[1. 1. 1. 1.]
  [1. 1. 1. 1.]
  [1. 1. 1. 1.]]]


print(np.ones((2, 3)))
[[1. 1. 1.]
 [1. 1. 1.]]









