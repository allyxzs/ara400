"""Verificação headless do ARA 400 Orquestra (Playwright).

Uso: ~/workspace/mazora-run/.venv/bin/python verify.py
"""
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = pathlib.Path.home() / "workspace/mazora-run/chrome-headless-shell-linux64/chrome-headless-shell"
URL = (ROOT / "index.html").as_uri()
results = []


def check(name, ok, extra=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f" ({extra})" if extra and not ok else ""))


def main():
    errors = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(CHROME), args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1280, "height": 900})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(URL)
        ev = lambda expr, arg=None: page.evaluate(f"(a) => {expr}", arg)

        check("sem erros de JS", not errors, "; ".join(errors))
        check("titulo", "ARA 400 Orquestra" in page.title())
        check("598 agentes catalogados", ev("window.Orquestra.AGENTES.length") == 598)
        check("598 cards renderizados", page.locator(".card").count() == 598)
        numeros = ev("window.Orquestra.AGENTES.map(a=>a.n)")
        check("numeros das familias (401-999, lacuna 515)", numeros == [401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471, 472, 473, 474, 475, 476, 477, 478, 479, 480, 481, 482, 483, 484, 485, 486, 487, 488, 489, 490, 491, 492, 493, 494, 495, 496, 497, 498, 499, 500, 501, 502, 503, 504, 505, 506, 507, 508, 509, 510, 511, 512, 513, 514, 516, 517, 518, 519, 520, 521, 522, 523, 524, 525, 526, 527, 528, 529, 530, 531, 532, 533, 534, 535, 536, 537, 538, 539, 540, 541, 542, 543, 544, 545, 546, 547, 548, 549, 550, 551, 552, 553, 554, 555, 556, 557, 558, 559, 560, 561, 562, 563, 564, 565, 566, 567, 568, 569, 570, 571, 572, 573, 574, 575, 576, 577, 578, 579, 580, 581, 582, 583, 584, 585, 586, 587, 588, 589, 590, 591, 592, 593, 594, 595, 596, 597, 598, 599, 600, 601, 602, 603, 604, 605, 606, 607, 608, 609, 610, 611, 612, 613, 614, 615, 616, 617, 618, 619, 620, 621, 622, 623, 624, 625, 626, 627, 628, 629, 630, 631, 632, 633, 634, 635, 636, 637, 638, 639, 640, 641, 642, 643, 644, 645, 646, 647, 648, 649, 650, 651, 652, 653, 654, 655, 656, 657, 658, 659, 660, 661, 662, 663, 664, 665, 666, 667, 668, 669, 670, 671, 672, 673, 674, 675, 676, 677, 678, 679, 680, 681, 682, 683, 684, 685, 686, 687, 688, 689, 690, 691, 692, 693, 694, 695, 696, 697, 698, 699, 700, 701, 702, 703, 704, 705, 706, 707, 708, 709, 710, 711, 712, 713, 714, 715, 716, 717, 718, 719, 720, 721, 722, 723, 724, 725, 726, 727, 728, 729, 730, 731, 732, 733, 734, 735, 736, 737, 738, 739, 740, 741, 742, 743, 744, 745, 746, 747, 748, 749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 765, 766, 767, 768, 769, 770, 771, 772, 773, 774, 775, 776, 777, 778, 779, 780, 781, 782, 783, 784, 785, 786, 787, 788, 789, 790, 791, 792, 793, 794, 795, 796, 797, 798, 799, 800, 801, 802, 803, 804, 805, 806, 807, 808, 809, 810, 811, 812, 813, 814, 815, 816, 817, 818, 819, 820, 821, 822, 823, 824, 825, 826, 827, 828, 829, 830, 831, 832, 833, 834, 835, 836, 837, 838, 839, 840, 841, 842, 843, 844, 845, 846, 847, 848, 849, 850, 851, 852, 853, 854, 855, 856, 857, 858, 859, 860, 861, 862, 863, 864, 865, 866, 867, 868, 869, 870, 871, 872, 873, 874, 875, 876, 877, 878, 879, 880, 881, 882, 883, 884, 885, 886, 887, 888, 889, 890, 891, 892, 893, 894, 895, 896, 897, 898, 899, 900, 901, 902, 903, 904, 905, 906, 907, 908, 909, 910, 911, 912, 913, 914, 915, 916, 917, 918, 919, 920, 921, 922, 923, 924, 925, 926, 927, 928, 929, 930, 931, 932, 933, 934, 935, 936, 937, 938, 939, 940, 941, 942, 943, 944, 945, 946, 947, 948, 949, 950, 951, 952, 953, 954, 955, 956, 957, 958, 959, 960, 961, 962, 963, 964, 965, 966, 967, 968, 969, 970, 971, 972, 973, 974, 975, 976, 977, 978, 979, 980, 981, 982, 983, 984, 985, 986, 987, 988, 989, 990, 991, 992, 993, 994, 995, 996, 997, 998, 999], str(numeros))
        check("lacuna 515 registrada", 515 not in numeros)
        check("categoria Dominio = 99", len(ev("window.Orquestra.categoria('Domínio')")) == 99)
        check("stat agentes", page.inner_text("#st-agentes") == "598")
        check("stat categorias", page.inner_text("#st-categorias") == "14")
        check("stat linguagens", page.inner_text("#st-linguagens") == "7")
        check("Lia 166 px opacos", ev("window.__liaOpacos") == 166, str(ev("window.__liaOpacos")))
        check("busca 'pulse' acha 426 e 641 (pulseira)", ev("window.Orquestra.buscar('pulse')") == [426, 641])
        check("busca '432' acha Regressa", ev("window.Orquestra.buscar('432')") == [432])
        check("busca vazia de resultado", ev("window.Orquestra.buscar('zzzz')") == [])
        check("estado vazio visivel", page.locator("#vazio").is_visible())
        ev("window.Orquestra.limpar()")
        check("categoria Social = 422,428", ev("window.Orquestra.categoria('Social')") == [422, 428])
        check("categoria Engenharia", ev("window.Orquestra.categoria('Engenharia')") == [402, 403, 404, 405, 406, 407, 408, 409, 410, 412, 413, 414, 415, 416, 417, 418, 419, 425, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 453, 455, 457, 458, 459, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 496, 497, 700, 701, 702, 703, 704, 705, 706, 707, 708, 709, 710, 711, 712, 713, 714, 715, 716, 717, 718, 719, 720, 721, 722, 723, 724, 725, 726, 727, 728, 729, 730, 731, 732, 733, 734, 735, 736, 737, 738, 739, 740, 741, 742, 743, 744, 745, 746, 747, 748, 749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 765, 766, 767, 768, 769, 770, 771, 772, 773, 774, 775, 776, 777, 778, 779, 780, 781, 782, 783, 784, 785, 786, 787, 788, 789, 790, 791, 792, 793, 794, 795, 796, 797, 798, 799])
        check("categoria Seguranca", ev("window.Orquestra.categoria('Segurança')") == [401, 411, 454, 456, 460, 471, 472, 473, 488])
        ev("window.Orquestra.limpar()")
        check("linguagem Python",
              ev("window.Orquestra.linguagem('Python')") == [405, 409, 411, 414, 416, 423, 425, 426, 429, 431, 432, 436, 439, 442, 444, 447, 449, 452, 454, 457, 461, 466, 470, 473, 476, 478, 483, 486, 490, 493, 497, 499, 500, 503, 507, 511, 516, 523, 527, 531, 535, 539, 543, 547, 551, 555, 563, 567, 571, 575, 579, 583, 587, 591, 595, 599, 602, 606, 610, 614, 618, 622, 626, 630, 634, 638, 642, 646, 650, 654, 658, 662, 666, 670, 674, 678, 682, 686, 690, 694, 698, 700, 701, 705, 709, 713, 717, 721, 725, 729, 734, 738, 742, 746, 750, 754, 758, 762, 766, 770, 774, 778, 782, 786, 790, 794, 798, 802, 806, 810, 814, 818, 822, 826, 830, 834, 838, 842, 846, 852, 856, 860, 864, 868, 872, 876, 880, 884, 888, 892, 896, 902, 906, 910, 914, 918, 922, 926, 930, 934, 938, 942, 946, 950, 954, 958, 962, 966, 970, 974, 978, 982, 986, 990, 994, 998])
        ev("window.Orquestra.limpar()")
        check("linguagem Rust",
              ev("window.Orquestra.linguagem('Rust')") == [407, 418, 438, 446, 459, 463, 465, 469, 480, 487, 495, 504, 508, 512, 524, 528, 532, 536, 540, 544, 548, 552, 556, 560, 564, 568, 572, 576, 580, 584, 588, 592, 596, 603, 607, 611, 615, 619, 623, 627, 631, 635, 639, 643, 647, 651, 655, 659, 663, 667, 671, 675, 679, 683, 687, 691, 695, 699, 706, 710, 714, 718, 722, 726, 730, 735, 739, 743, 747, 751, 755, 759, 763, 767, 771, 775, 779, 783, 787, 791, 795, 799, 803, 807, 811, 815, 819, 823, 827, 831, 835, 839, 843, 847, 853, 857, 861, 865, 869, 873, 877, 881, 885, 889, 893, 897, 903, 907, 911, 915, 919, 923, 927, 931, 935, 939, 943, 947, 951, 955, 959, 963, 967, 971, 975, 979, 983, 987, 991, 995, 999])
        ev("window.Orquestra.limpar()")
        links = ev("[...document.querySelectorAll('a.repo')].map(a=>a.href)")
        check("links dos repos", links == [f"https://github.com/allyxzs/ara{n}" for n in numeros], str(links))
        check("aria-labels nos links", ev("[...document.querySelectorAll('a.repo')].every(a=>a.getAttribute('aria-label'))"))
        check("busca com aria-label", bool(page.get_attribute("#busca", "aria-label")))
        check("chips com aria-pressed", page.locator(".chip[aria-pressed]").count() == 15)
        check("resultado aria-live", page.get_attribute("#resultado", "aria-live") == "polite")
        foco = page.evaluate("""() => { const s=[...document.styleSheets].flatMap(sh=>{try{return [...sh.cssRules]}catch(e){return[]}});
            return s.some(r=>r.selectorText && r.selectorText.includes(':focus-visible')); }""")
        check("foco visivel definido", foco)
        check("sem overflow desktop", ev("document.documentElement.scrollWidth <= 1280"))
        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_timeout(200)
        check("sem overflow em 390px", ev("document.documentElement.scrollWidth <= 390"),
              str(ev("document.documentElement.scrollWidth")))
        check("cards empilham no mobile", ev("getComputedStyle(document.querySelector('.grade')).gridTemplateColumns.split(' ').length") == 1)
        b.close()
    print(f"\n{sum(results)}/{len(results)} checks")
    raise SystemExit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
