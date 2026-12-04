
"""
Processes employee payroll information and creates
a pay stub for each employee.
"""

import utilities


# this function calculates the employee's base pay and overtime pay
def calculate_pay(hours, rate):
    """
    Calculates an employee's base pay and overtime pay.

    Args:
        hours (float): The number of hours worked.
        rate (float): The employee's hourly pay rate.

    Returns:
        tuple: The employee's base pay and overtime pay.
    """

    # checks if the employee worked overtime
    if hours > 40:
        base_pay = 40 * rate
        overtime_pay = (hours - 40) * rate * 1.5

    else:
        base_pay = hours * rate
        overtime_pay = 0

    return round(base_pay, 2), round(overtime_pay, 2)


# this function calculates the employee's retirement contribution
def calculate_retirement(gross_pay, retirement_rate):
    """
    Calculates the employee's retirement contribution.

    Args:
        gross_pay (float): The employee's gross pay.
        retirement_rate (float): The retirement contribution rate.

    Returns:
        float: The employee's retirement contribution.
    """

    # calculates the retirement contribution
    return round(gross_pay * retirement_rate, 2)


# this function calculates the employee's taxable pay
def calculate_taxable_pay(gross_pay, retirement, med_ins):
    """
    Calculates the employee's taxable pay.

    Args:
        gross_pay (float): The employee's gross pay.
        retirement (float): The retirement contribution.
        med_ins (float): The medical insurance payment.

    Returns:
        float: The employee's taxable pay.
    """

    # subtracts retirement and medical insurance from gross pay
    return round(gross_pay - retirement - med_ins, 2)


# this function calculates the employee's taxes
def calculate_taxes(taxable_pay, fed_rate, state_rate, ss_rate):
    """
    Calculates the employee's federal, state, and Social Security taxes.

    Args:
        taxable_pay (float): The employee's taxable pay.
        fed_rate (float): The federal tax rate.
        state_rate (float): The state tax rate.
        ss_rate (float): The Social Security tax rate.

    Returns:
        tuple: Federal, state, and Social Security taxes.
    """

    # calculates each tax using taxable pay
    federal_tax = round(taxable_pay * fed_rate, 2)
    state_tax = round(taxable_pay * state_rate, 2)
    ss_tax = round(taxable_pay * ss_rate, 2)

    return federal_tax, state_tax, ss_tax


# this function calculates the employee's net pay
def calculate_net_pay(taxable_pay, federal_tax, state_tax, ss_tax):
    """
    Calculates the employee's net pay.

    Args:
        taxable_pay (float): The employee's taxable pay.
        federal_tax (float): The federal tax payment.
        state_tax (float): The state tax payment.
        ss_tax (float): The Social Security tax payment.

    Returns:
        float: The employee's net pay.
    """

    # subtracts all taxes from taxable pay
    return round(taxable_pay - federal_tax - state_tax - ss_tax, 2)


# this function creates a formatted pay stub for an employee
def create_pay_stub(name, hours, rate, base_pay, overtime_pay,
                    gross_pay, retirement, med_ins, taxable_pay,
                    federal_tax, state_tax, ss_tax, net_pay):
    """
    Creates a formatted pay stub for an employee.

    Args:
        name (str): The employee's name.
        hours (float): The number of hours worked.
        rate (float): The employee's hourly pay rate.
        base_pay (float): The employee's regular pay.
        overtime_pay (float): The employee's overtime pay.
        gross_pay (float): The employee's gross pay.
        retirement (float): The retirement contribution.
        med_ins (float): The medical insurance payment.
        taxable_pay (float): The employee's taxable pay.
        federal_tax (float): The federal tax payment.
        state_tax (float): The state tax payment.
        ss_tax (float): The Social Security tax payment.
        net_pay (float): The employee's net pay.

    Returns:
        str: The formatted employee pay stub.
    """

    # creates the employee's pay stub
    pay_stub = (
        f"Employee Name: {name}\n"
        f"   ----- Gross Pay Calculation ------\n"
        f"   Hours Worked: {hours:7.2f}\n"
        f"       Pay Rate: $ {rate:7.2f} per hour\n"
        f"       Base Pay: $ {base_pay:7.2f}\n"
        f"   Overtime Pay: $ {overtime_pay:7.2f}\n"
        f"      Gross Pay: $ {gross_pay:7.2f}\n"
        "\n"
        f"   ----- Deductions -----------------\n"
        f"    Retirement: $ {retirement:7.2f}\n"
        f"Medical Insurance: $ {med_ins:7.2f}\n"
        f"      Taxable Pay: $ {taxable_pay:7.2f}\n"
        "\n"
        f"   ----- Tax Calculations -----------\n"
        f"    Federal Tax: $ {federal_tax:7.2f}\n"
        f"      State Tax: $ {state_tax:7.2f}\n"
        f"Social Security: $ {ss_tax:7.2f}\n"
        "\n"
        f"         Net Pay: $ {net_pay:7.2f}\n"
        "\n"
        "-------------------- Cut Here -------------------------------\n"
        "\n"
    )

    return pay_stub


# this function processes one employee's information
def process_employee(line):
    """
    Processes one employee's payroll information.

    Args:
        line (str): A line containing the employee's payroll information.

    Returns:
        str: The employee's formatted pay stub.
    """

    # separates the employee's information
    (name, hours, rate, fed_rate, state_rate, ss_rate,
     retirement_rate, med_ins) = line.strip().split(",")

    # converts the employee's information into floats
    hours = float(hours)
    rate = float(rate)
    fed_rate = float(fed_rate)
    state_rate = float(state_rate)
    ss_rate = float(ss_rate)
    retirement_rate = float(retirement_rate)
    med_ins = float(med_ins)

    # calculates the employee's base pay and overtime pay
    base_pay, overtime_pay = calculate_pay(hours, rate)

    # calculates the employee's gross pay
    gross_pay = round(base_pay + overtime_pay, 2)

    # calculates the employee's retirement contribution
    retirement = calculate_retirement(gross_pay, retirement_rate)

    # calculates the employee's taxable pay
    taxable_pay = calculate_taxable_pay(gross_pay, retirement, med_ins)

    # calculates the employee's taxes
    federal_tax, state_tax, ss_tax = calculate_taxes(
        taxable_pay, fed_rate, state_rate, ss_rate
    )

    # calculates the employee's net pay
    net_pay = calculate_net_pay(
        taxable_pay, federal_tax, state_tax, ss_tax
    )

    # creates and returns the employee's pay stub
    return create_pay_stub(
        name, hours, rate, base_pay, overtime_pay,
        gross_pay, retirement, med_ins, taxable_pay,
        federal_tax, state_tax, ss_tax, net_pay
    )


# this function processes the entire payroll file
def process_payroll(input_file, output_file):
    """
    Reads employee information and writes their pay stubs.

    Args:
        input_file: An open file containing employee information.
        output_file: An open file where pay stubs will be written.

    Returns:
        None.
    """

    # reads each line in the input file
    for line in input_file:

        # skips blank lines and comment lines
        if not line.strip() or line.startswith("#"):
            continue

        # processes the employee's information
        pay_stub = process_employee(line)

        # writes the pay stub to the output file
        output_file.write(pay_stub)


# this function runs the payroll program
def main():
    """
    Runs the payroll program.

    Args:
        None.

    Returns:
        None.
    """

    # gets the payroll input file
    input_file = utilities.get_file(
        "Enter the name of the payroll input file: "
    )

    # gets the name of the output file
    output_file_name = utilities.ask_user_str(
        "Enter the name of the payroll output file: "
    )

    # opens the output file and processes the payroll
    with input_file:
        with open(output_file_name, "w") as output_file:

            process_payroll(input_file, output_file)

    print("Payroll processing complete.")


if __name__ == "__main__":
    main()
