from data_generation.generate_contract import (
    generate_contract,
    save_contract
)


def main():
    template_path = "data/templates/nda_template.txt"

    values = {
        "company_a": "Delta Ltd",
        "company_b": "Orion Ltd",
        "start_date": "1 March 2027",
        "duration_years": 3,
        "notice_days": 45
    }

    contract_text = generate_contract(template_path, values)

    output_path = "data/generated/nda_delta_orion.txt"

    save_contract(output_path, contract_text)

    print("Contract generated successfully.")
    print("Saved to:", output_path)


if __name__ == "__main__":
    main()