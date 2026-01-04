# This python script aims to test the inverse kinematics functionality of the Yoeng Arm V1 robotic arm.
# By taking in a target position, we shall compute the anghles required for our end efforter to reach the target.
import math

BASE_HEIGHT = 34    # height from ground to shoulder joint, M1
L1 = 80            # length of arm from M1 to M2
L2 = 80            # length of arm from M2 to end effector


def ik_2d(x, z, elbow_up=True):
    z_eff = z - BASE_HEIGHT
    r = math.sqrt(x**2 + z_eff**2)

    if r > (L1 + L2) or r < abs(L1 - L2):
        raise ValueError("Target unreachable")

    cos_q2 = (r**2 - L1**2 - L2**2) / (2 * L1 * L2)
    cos_q2 = max(min(cos_q2, 1.0), -1.0)

    sin_q2 = math.sqrt(1 - cos_q2**2)
    if not elbow_up:
        sin_q2 = -sin_q2

    q2 = math.atan2(sin_q2, cos_q2)

    k1 = L1 + L2 * cos_q2
    k2 = L2 * sin_q2
    q1 = math.atan2(z_eff, x) - math.atan2(k2, k1)

    return q1, q2

def fk_2d(q1, q2):
    x = L1 * math.cos(q1) + L2 * math.cos(q1 + q2)
    z = BASE_HEIGHT + L1 * math.sin(q1) + L2 * math.sin(q1 + q2)
    return x, z


if __name__ == "__main__":
    test_targets = [
        (120, 80),
        (100, 60),
        (80, 100),
    ]

    for x, z in test_targets:
        print(f"\nTarget: x={x}, z={z}")

        try:
            q1, q2 = ik_2d(x, z)

            print(f"Shoulder: {math.degrees(q1):.2f}°")
            print(f"Elbow   : {math.degrees(q2):.2f}°")

            # FK check
            x_fk, z_fk = fk_2d(q1, q2)
            print(f"FK check → x={x_fk:.2f}, z={z_fk:.2f}")

        except ValueError as e:
            print(f"IK error: {e}")
