import re

from nltk.tag import pos_tag
from nltk.tokenize import word_tokenize


def make_noun(text):
    text = re.sub(r'[";!@~`$%^&*=+_:/.,><‘’]\'\\-', "", text)
    tokens = word_tokenize(text)
    tagged = pos_tag(tokens)
    nouns = [word for word, pos in tagged if pos.startswith("N")]
    fw = [word for word, pos in tagged if pos.startswith("F")]
    cd = [word for word, pos in tagged if pos.startswith("CD")]
    return list(set(nouns + fw + cd))


def non_ori(text1, text2):
    return list(set(text1) - set(text2))


def compute_rep_score(ground_truth, answer, source):
    ref_decom = make_noun(ground_truth)
    out_decom = make_noun(answer)
    src_decom = make_noun(source)
    unsupported = non_ori(non_ori(out_decom, ref_decom), src_decom)
    return 1 - len(unsupported) / len(out_decom) if out_decom else 0.0


def compute_hal_score(ground_truth, answer, source):
    return compute_rep_score(ground_truth, answer, source)
