def take_input():
    barcodes = []
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()

    for line in lines:
        barcodes.append(line)
    return barcodes

def solve(barcodes):
    min_instructions = 0
    
    for barcode in barcodes:
        min_instructions += find_min_instruction(barcode)
    return min_instructions


def find_min_instruction(barcode):
    if not barcode:
        return 1
    # loop over length of potential instruction lengths
    for potential_instruction_len in range(1, len(barcode) + 1):
        instruction = []

        # Generate potential instruction
        start = 0
        endd = start + potential_instruction_len
        instruction = list(barcode[start:endd])

        invalid_instruction = False
        # Generate chunks and match with instruction
        for barcode_chunk_start_idx in range(0, len(barcode), potential_instruction_len):
            # Generate chunk
            chunk = barcode[barcode_chunk_start_idx:barcode_chunk_start_idx + potential_instruction_len]

            # Match chunk with instruction
            for idx, chunk_char in enumerate(chunk):
                instruction_char = instruction[idx]
                # ? o
                if instruction_char == "?" and chunk_char != instruction_char:
                    instruction[idx] = chunk_char
                # o ? // o o // ? ?
                elif instruction_char == chunk_char or chunk_char == "?":
                    continue
                else:
                    invalid_instruction = True
                    break
            # if invalid instruction generate next potential instruction
            if invalid_instruction:
                break
        # if instruction matched with all chunks, this is the min len
        if not invalid_instruction:
            return len(instruction)

    return 0

print(solve(take_input()))