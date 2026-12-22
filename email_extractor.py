import re


def extract_emails(
    input_file="sample_text.txt", output_file="extracted_emails.txt"
):
  try:
    with open(input_file, "r", encoding="utf-8") as file:
      content = file.read()

    # Email address dhundhne ka regex pattern
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    emails = sorted(set(re.findall(email_pattern, content)))

    with open(output_file, "w", encoding="utf-8") as file:
      for email in emails:
        file.write(email + "\n")

    print(f"Done! {len(emails)} email(s) found and saved to '{output_file}'.")
  except FileNotFoundError:
    print(f"Error: '{input_file}' file nahi mili.")


if __name__ == "__main__":
  # Demo ke liye ek sample file apne aap ban jayegi
  try:
    with open("sample_text.txt", "x", encoding="utf-8") as f:
      f.write("Contact us at support@example.com or sales@company.org.\n")
      f.write("Admin email: hareram.dev@gmail.com\n")
  except FileExistsError:
    pass

  extract_emails()
