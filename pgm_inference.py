import numpy as np

def distr_values(cpt,parents,values,spaces):

        if not parents:
            return cpt

        else:
            cptInd = [spaces[p].index(values[p]) for p in parents]
            return cpt[tuple(cptInd)]


def distr_sample(space, distr):
    sample = np.random.choice(a=space, size= 1,  replace=True, p=distr)
    prob = distr[space.index(sample.item())]
    return [sample.item(), prob.item()]

def pgm_evalsample(spaces, graph, cpts, assign):
    samples = []
    probs = []

    for ind, var in enumerate(assign):

        distr = distr_values(cpts[ind], graph[ind], assign, spaces)

        if var is not None:
            samples.append(var)
            ind2 = distr[(spaces[ind]).index(var)]
            probs.append(float(ind2))

        if var is None:
            samp = distr_sample(spaces[ind],distr)
            assign[ind] = samp[0]
            samples.append(samp[0])
            probs.append(samp[1])

    joint = float(np.prod(probs))
    return samples, probs, joint
