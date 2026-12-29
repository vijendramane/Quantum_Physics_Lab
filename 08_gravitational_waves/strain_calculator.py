"""Calculate differential arm length change for ideal plus polarization."""
def differential_length(strain, arm_length):
    if arm_length <= 0: raise ValueError('Arm length must be positive')
    return strain*arm_length

if __name__ == '__main__':
    h,L = 1e-21,4000
    print(f'Strain: {h:.2e}')
    print(f'Differential arm change: {differential_length(h,L):.2e} m')
