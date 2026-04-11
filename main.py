import string

domain = "www.münchen.com"
parts = domain.lower().split(".")


# -----------------------------
# Punycode helpers
# -----------------------------


def encode_digit(d):
    """Return the punycode digit character."""
    if 0 <= d <= 25:
        return chr(ord("a") + d)
    return chr(ord("0") + (d - 26))


def adapt(delta, num_points, first_time):
    """Adapt the bias value."""
    if first_time:
        delta //= 700
    else:
        delta //= 2

    delta += delta // num_points

    k = 0
    while delta > 455:
        delta //= 35
        k += 36

    return k + (36 * delta) // (delta + 38)


# -----------------------------
# Label encoding
# -----------------------------


def encode_label(label):
    """Encode one domain label to punycode."""
    basic_output = ""
    all_code_points = [ord(char) for char in label]

    for char in label:
        if char in string.ascii_lowercase or char in string.digits or char == "-":
            basic_output += char

    if basic_output == label:
        return label

    n = 128
    delta = 0
    bias = 72

    output = basic_output
    handled = len(basic_output)

    if basic_output:
        output += "-"

    while handled < len(all_code_points):
        m = min(code_point for code_point in all_code_points if code_point >= n)

        delta += (m - n) * (handled + 1)
        n = m

        for code_point in all_code_points:
            if code_point < n:
                delta += 1

            if code_point == n:
                q = delta
                k = 36

                while True:
                    if k <= bias:
                        t = 1
                    elif k >= bias + 26:
                        t = 26
                    else:
                        t = k - bias

                    if q < t:
                        break

                    output += encode_digit(t + ((q - t) % (36 - t)))
                    q = (q - t) // (36 - t)
                    k += 36

                output += encode_digit(q)
                bias = adapt(delta, handled + 1, handled == len(basic_output))
                delta = 0
                handled += 1

        delta += 1
        n += 1

    return "xn--" + output


encoded_parts = []

for part in parts:
    encoded_parts.append(encode_label(part))

encoded_domain = ".".join(encoded_parts)

print(encoded_domain)
