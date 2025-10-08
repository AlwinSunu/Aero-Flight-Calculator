while True:
    a = input("Do you want to continue? Type yes or no: ").strip().lower()

    if a == "no":
        print("Exiting program.")
        break

    cl = float(input("Enter Cl at cruise angle: "))
    cd = float(input("Enter Cd at cruise angle: "))

    # Constants
    rho = 1.225     # air density (kg/m^3)
    c_ = 0.15325    # mean aerodynamic chord (m)
    mu = 1.7e-5     # dynamic viscosity (kg/m*s)
    max_weight = 1.08 * 9.81  # convert kg to Newtons
    s = 135000 / 1e6  # convert mm² to m² (since 1 m² = 1e6 mm²)

    # ✅ Correct velocity formula (square root)
    v = (2 * max_weight / (rho * s * cl)) ** 0.5
    print(f"\nCalculated Velocity: {v:.2f} m/s")

    # Reynolds number
    reynolds_num = (rho * v * c_) / mu
    print("Reynolds Number: {}".format(int(reynolds_num)))


