"""
Jurassic World is preparing for a big announcement: they’re unveiling another new dinosaur. Hidden within ancient ambers lies a genetic goldmine of codon sequences (aka DNA). This task requires careful handling of the genetic material. We need to develop software that filters, recombines, and analyzes these codon sequences to assemble viable genetic chains.

The accepted files are added to the folder
"""
def read_dna(filename):
    # reads lines from file, ignores 'ERROR' and empty lines
    dna_strands = []
    with open(filename, 'r') as file:
        for line in file:
            each_line = line.strip()
            if each_line != 'ERROR' and each_line:
                dna_strands.append(each_line)
    return dna_strands
        
def shuffle(cleaned_dna):
    # interleaves left and right halves of DNA list
    new_dna = []
    left_dna = cleaned_dna[:len(cleaned_dna)//2]
    right_dna = cleaned_dna[len(cleaned_dna)//2:]

    while left_dna and right_dna:
        new_dna.append(left_dna.pop())
        new_dna.append(right_dna.pop())
    return new_dna         

def select_strands(shuffled_dna, num_strands):
    # selects the requested number of strands from shuffled_dna
    if len(shuffled_dna) >= num_strands:
        if num_strands == 1:
            return shuffled_dna.pop()
        else:
            dna_list = []
            for _ in range(num_strands):
                dna_list.append(shuffled_dna.pop())
            return dna_list
    else:
        return None
    
def strand_stability(dna_strand):
    # assigns stability value based on starting letter
    starting_letter = dna_strand[0]
    if starting_letter == 'U':
        return 2
    elif starting_letter == 'C':
        return 3
    elif starting_letter == 'A':
        return 4
    elif starting_letter == 'G':
        return 5

def chain_stability(dna_chain):
    # computes total stability of a DNA chain
    stability_values = [strand_stability(s) for s in dna_chain]
    return sum(stability_values)

def needs_mutation(dna_chain):
    # checks if chain stability is below threshold
    return chain_stability(dna_chain) < 10

def mutate_chain(dna_chain, shuffled_dna):
    # adds new strand if chain is unstable
    if len(shuffled_dna) > 0 and needs_mutation(dna_chain):
        new_strand = select_strands(shuffled_dna, 1)
        dna_chain.append(new_strand)
            
def compare_chains(chain_1, chain_2):
    # compares two chains and returns outcome
    stability_1 = chain_stability(chain_1)
    stability_2 = chain_stability(chain_2)
    if stability_1 > 14 and stability_2 > 14:
        return 'Both are unstable.'
    elif stability_1 > 14:
        return 'Chain 2 wins.'
    elif stability_2 > 14:
        return 'Chain 1 wins.'
    elif stability_1 == stability_2:
        return 'Tie!'
    elif stability_1 > stability_2:
        return 'Chain 1 wins.'
    else:
        return 'Chain 2 wins.'
            
def main():
    filename = input('Enter a filename: ')
    cleaned_dna = read_dna(filename)
    shuffled_dna = shuffle(cleaned_dna) 

    while len(shuffled_dna) > 6:
        chain_1 = select_strands(shuffled_dna, 3)
        chain_2 = select_strands(shuffled_dna, 3)
        print(f'\nChain 1 before: {chain_1}')
        print(f'Chain 2 before: {chain_2}')
        mutate_chain(chain_1, shuffled_dna)
        mutate_chain(chain_2, shuffled_dna)
        print(f'Chain 1 after: {chain_1}')
        print(f'Chain 2 after: {chain_2}')
        print(compare_chains(chain_1, chain_2))

main()
