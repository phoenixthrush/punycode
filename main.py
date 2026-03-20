import string

domain = "www.münchen.com"
parts = domain.lower().split(".")


def encode_label(label):
    basic_output = ""
    all_code_points = [ord(char) for char in label]

    for char in label:
        if char in string.ascii_lowercase or char in string.digits or char == "-":
            basic_output += char

    if basic_output == label:
        return label

    non_basic_code_points = []

    for code_point in all_code_points:
        if code_point > 127:
            non_basic_code_points.append(code_point)

    smallest_non_basic = min(non_basic_code_points)
    n = 128
    delta = 0
    bias = 72
    handled = len(basic_output)

    # TODO: Variable-length encoding

    final_output = "xn--" + basic_output + "-"

    return final_output


encoded_parts = []

for part in parts:
    encoded_parts.append(encode_label(part))

encoded_domain = ".".join(encoded_parts)

print(encoded_domain)
