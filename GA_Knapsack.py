import random

# =====================
# DATA BARANG
# =====================

barang=[

# ("Nama",Keuntungan,Ukuran)

]

kapasitas=0

# =====================

jumlah_populasi=20
jumlah_generasi=50

prob_crossover=0.8
prob_mutasi=0.1

# =====================

def fitness(individu):

    total_profit=0
    total_weight=0

    for i in range(len(individu)):

        if individu[i]==1:

            total_profit+=barang[i][1]
            total_weight+=barang[i][2]

    if total_weight>kapasitas:
        return 0

    return total_profit


def init_pop():

    pop=[]

    for i in range(jumlah_populasi):

        pop.append(

            [random.randint(0,1)

            for j in range(len(barang))]

        )

    return pop


def roulette(pop,fit):

    total=sum(fit)

    if total==0:

        idx=random.randint(
            0,
            len(pop)-1
        )

        return pop[idx]

    pick=random.uniform(0,total)

    current=0

    for i in range(len(pop)):

        current+=fit[i]

        if current>=pick:

            return pop[i]


def crossover(p1,p2):

    titik=random.randint(
        1,
        len(p1)-1
    )

    c1=p1[:titik]+p2[titik:]
    c2=p2[:titik]+p1[titik:]

    return c1,c2


def mutation(child):

    a=random.randint(
        0,
        len(child)-1
    )

    b=random.randint(
        0,
        len(child)-1
    )

    child[a],child[b]=child[b],child[a]

    return child


pop=init_pop()

for gen in range(jumlah_generasi):

    fit=[fitness(i) for i in pop]

    new=[]

    while len(new)<jumlah_populasi:

        p1=roulette(pop,fit)
        p2=roulette(pop,fit)

        if random.random()<prob_crossover:

            c1,c2=crossover(p1,p2)

        else:

            c1=p1[:]
            c2=p2[:]

        if random.random()<prob_mutasi:

            c1=mutation(c1)

        if random.random()<prob_mutasi:

            c2=mutation(c2)

        new.extend([c1,c2])

    pop=new[:jumlah_populasi]

fit=[fitness(i) for i in pop]

best=max(fit)

idx=fit.index(best)

best_individu=pop[idx]

print("Fitness Terbaik :",best)

print("Kromosom :",best_individu)

print()

print("Barang Terpilih")

for i in range(len(best_individu)):

    if best_individu[i]==1:

        print(barang[i][0])