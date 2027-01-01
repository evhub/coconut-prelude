#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf09171e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_latex_packages.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""Tests for Text.LaTeX.Packages (the HaTeX package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import math  #3 (line in Coconut source)

from prelude import IO  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import Unit  #5 (line in Coconut source)
from prelude import mapM_  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import putStr  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #5 (line in Coconut source)
from prelude.base.classes import liftIO  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Acronym as Acronym  #8 (line in Coconut source)
import prelude.Text.LaTeX.Packages.AMSFonts as Fonts  #9 (line in Coconut source)
import prelude.Text.LaTeX.Packages.AMSMath as M  #10 (line in Coconut source)
import prelude.Text.LaTeX.Packages.AMSSymb as Symb  #11 (line in Coconut source)
import prelude.Text.LaTeX.Packages.AMSThm as Thm  #12 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Babel as Babel  #13 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Beamer as Beamer  #14 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Bigstrut as Bigstrut  #15 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Color as Colors  #16 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Fancyhdr as Fancy  #17 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Fontenc as Fontenc  #18 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Geometry as Geometry  #19 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Graphicx as Graphicx  #20 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Hyperref as Hyperref  #21 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Inputenc as Inputenc  #22 (line in Coconut source)
import prelude.Text.LaTeX.Packages.LongTable as LongTable  #23 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Lscape as Lscape  #24 (line in Coconut source)
import prelude.Text.LaTeX.Packages.LTableX as LTableX  #25 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Multirow as Multirow  #26 (line in Coconut source)
import prelude.Text.LaTeX.Packages.QRCode as QRCode  #27 (line in Coconut source)
import prelude.Text.LaTeX.Packages.Relsize as Relsize  #28 (line in Coconut source)
import prelude.Text.LaTeX.Packages.TabularX as TabularX  #29 (line in Coconut source)
import prelude.Text.LaTeX.Packages.TikZ.Simple as Simple  #30 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX")  # NOQA (all of it is used)  #31 (line in Coconut source)
from prelude.Text.LaTeX import *  # NOQA (all of it is used)  #31 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is used)  #31 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Packages.BibLaTeX")  # NOQA (all of it is tested)  #32 (line in Coconut source)
from prelude.Text.LaTeX.Packages.BibLaTeX import *  # NOQA (all of it is tested)  #32 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #32 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Packages.TikZ")  # NOQA (all of it is tested)  #33 (line in Coconut source)
from prelude.Text.LaTeX.Packages.TikZ import *  # NOQA (all of it is tested)  #33 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #33 (line in Coconut source)
from prelude.Text.LaTeX.Packages.TikZ import _coconut_op_U2d_U3e_U2d  #34 (line in Coconut source)
from prelude.Text.LaTeX.Packages.TikZ import _coconut_op_U2d_U3e_U3e  #34 (line in Coconut source)
from prelude.Text.LaTeX.Packages.Trees import Leaf  #35 (line in Coconut source)
from prelude.Text.LaTeX.Packages.Trees import Node  #35 (line in Coconut source)
from prelude.Text.LaTeX.Packages.Trees.Qtree import rendertree  #36 (line in Coconut source)
from prelude.Text.LaTeX.Packages.Trees.Qtree import tree  #36 (line in Coconut source)


def rendered(cases):  #39 (line in Coconut source)
    return [render(l) for l, _ in cases]  #39 (line in Coconut source)



def expected(cases):  #42 (line in Coconut source)
    return [s for _, s in cases]  #42 (line in Coconut source)



def test_math():  #45 (line in Coconut source)
    cases = [(  #46 (line in Coconut source)
            M.align_(["x" & ((M.equals)(1, raw("y"))), "z"]),  #48 (line in Coconut source)
            r"\begin{align*}x&1=y\\[0em]z\end{align*}"), (  #49 (line in Coconut source)
            M.pmatrix(nothing, [[1, 2], [3, "x"]]),  #52 (line in Coconut source)
            r"\begin{pmatrix}1&2\\[0em]3&x\\[0em]\end{pmatrix}"),  #53 (line in Coconut source)
        (M.bmatrix(Just(HRight()), [[1,],]), r"\begin{bmatrix*}[r]1\\[0em]\end{bmatrix*}"),  #55 (line in Coconut source)
        (M.tfrac(1, 2), r"\tfrac{1}{2}"),  #56 (line in Coconut source)
        (M.eqref("one"), r"\eqref{one}"),  #57 (line in Coconut source)
        ((_coconut_op_U3c_U3e)(Fonts.reals, Fonts.trealPart("x")), r"\mathbb{R}\Re{}x"),  #58 (line in Coconut source)
        (Symb.vartriangleleft, r"\vartriangleleft{}")]  #59 (line in Coconut source)
    assert rendered(cases) == expected(cases)  #61 (line in Coconut source)



def test_theorems():  #64 (line in Coconut source)
    cases = [  #65 (line in Coconut source)
        (Thm.theoremstyle(Thm.Definition()), r"\theoremstyle{definition}"),  #66 (line in Coconut source)
        (Thm.theoremstyle(Thm.CustomThmStyle("mine")), r"\theoremstyle{mine}"),  #67 (line in Coconut source)
        (Thm.newtheorem("prop", "Proposition"), r"\newtheorem{prop}{Proposition}"),  #68 (line in Coconut source)
        (Thm.theorem("prop", "1 & 2"), r"\begin{prop}1 \& 2\end{prop}"), (  #69 (line in Coconut source)
            Thm.proof(Just("Mine"), "See", Thm.qed),  #71 (line in Coconut source)
            r"\begin{proof}[Mine]See\qed{}\end{proof}"),  #72 (line in Coconut source)
        (Thm.proof(nothing, "See"), r"\begin{proof}See\end{proof}")]  #74 (line in Coconut source)
    assert rendered(cases) == expected(cases)  #76 (line in Coconut source)



def test_slides():  #79 (line in Coconut source)
    cases = [(  #80 (line in Coconut source)
            Beamer.frame(  #82 (line in Coconut source)
                Beamer.frametitle("One"),  #83 (line in Coconut source)
                "Here ",  #84 (line in Coconut source)
                Beamer.alert([Beamer.FromSlide(2),], "it is"),  #85 (line in Coconut source)
                Beamer.pause),  #86 (line in Coconut source)
            r"\begin{frame}\frametitle{One}Here \alert<2->{it is}\pause{}\end{frame}"), (  #88 (line in Coconut source)
            Beamer.uncover(  #91 (line in Coconut source)
                [Beamer.OneSlide(1), Beamer.ToSlide(3), Beamer.FromToSlide(4, 5)], "x"),  #92 (line in Coconut source)
            r"\uncover<1,-3,4-5>{x}"),  #94 (line in Coconut source)
        (Beamer.beameritem([Beamer.OneSlide(2),]), r"\item<2>"),  #96 (line in Coconut source)
        (Beamer.block("A", "x", textbf("y")), r"\begin{block}{A}x\textbf{y}\end{block}"), (  #97 (line in Coconut source)
            Beamer.setbeamercovered(  #99 (line in Coconut source)
                [Beamer.Transparent(Just(0.5)), Beamer.HighlyDynamic()]),  #100 (line in Coconut source)
            r"\setbeamercovered{transparent=0.5,highlydynamic}"),  #102 (line in Coconut source)
        (Beamer.usetheme(Beamer.CambridgeUS()), r"\usetheme{CambridgeUS}")]  #104 (line in Coconut source)
    assert rendered(cases) == expected(cases)  #106 (line in Coconut source)



def test_colors():  #109 (line in Coconut source)
    cases = [(  #110 (line in Coconut source)
            Colors.textcolor(Colors.ModColor(Colors.RGB(1, 0, 0.5)), "x"),  #112 (line in Coconut source)
            r"\textcolor[rgb]{1,0,0.5}{x}"), (  #113 (line in Coconut source)
            Colors.colorbox(Colors.ModColor(Colors.RGB255(1, 2, 3)), "x"),  #116 (line in Coconut source)
            r"\colorbox[RGB]{1,2,3}{x}"), (  #117 (line in Coconut source)
            Colors.fcolorbox(  #120 (line in Coconut source)
                Colors.DefColor(Colors.Red()), Colors.DvipsColor(Colors.Apricot()), "x"),  #121 (line in Coconut source)
            r"\fcolorbox{red}{Apricot}{x}"),  #123 (line in Coconut source)
        (Colors.color(Colors.ModColor(Colors.HTML("00FF00"))), r"\color[HTML]{00FF00}"),  #125 (line in Coconut source)
        (Colors.normalcolor, r"\normalcolor{}")]  #126 (line in Coconut source)
    assert rendered(cases) == expected(cases)  #128 (line in Coconut source)



def test_images_and_links():  #131 (line in Coconut source)
    cases = [(  #132 (line in Coconut source)
            Graphicx.includegraphics(  #134 (line in Coconut source)
                [Graphicx.IGWidth(Cm(5)), Graphicx.KeepAspectRatio(True)], "a_b.png"),  #135 (line in Coconut source)
            r"\includegraphics[width=5cm,keepaspectratio=true]{a_b.png}"),  #137 (line in Coconut source)
        (Graphicx.includegraphics([], "a.png"), r"\includegraphics{a.png}"),  #139 (line in Coconut source)
        (Graphicx.rotatebox(45, "x"), r"\rotatebox{45}{x}"),  #140 (line in Coconut source)
        (Graphicx.scalebox(2, Just(0.5), "x"), r"\scalebox{2}[0.5]{x}"),  #141 (line in Coconut source)
        (Graphicx.resizebox(Cm(1), Mm(2), "x"), r"\resizebox{1cm}{2mm}{x}"),  #142 (line in Coconut source)
        (Hyperref.href([], "https://a.b/~c", "50%"), r"\href{https://a.b/~c}{50\%}"), (  #143 (line in Coconut source)
            Hyperref.href([Hyperref.HRefPage(2),], Hyperref.createURL("x"), "y"),  #145 (line in Coconut source)
            r"\href[page=2]{x}{y}"),  #146 (line in Coconut source)
        (Hyperref.autoref("fig"), r"\autoref{fig}"), (  #148 (line in Coconut source)
            usepackage([Hyperref.pdftitle("T"),], Hyperref.hyperref),  #150 (line in Coconut source)
            r"\usepackage[pdftitle={T}]{hyperref}"),  #151 (line in Coconut source)
        (Hyperref.pdftrapped(Just(True)), r"pdftrapped={True}"),  #153 (line in Coconut source)
        (Hyperref.pdfpagelayout(Hyperref.TwoPageLeft()), r"pdfpagelayout={TwoPageLeft}")]  #154 (line in Coconut source)
    assert rendered(cases) == expected(cases)  #156 (line in Coconut source)



def test_tables():  #159 (line in Coconut source)
    cases = [(  #160 (line in Coconut source)
            Multirow.multirow(nothing, 4, nothing, In(1), nothing, "x") & "y",  #162 (line in Coconut source)
            r"\multirow{4}{1in}{x}&y"), (  #163 (line in Coconut source)
            Multirow.multirow(  #166 (line in Coconut source)
                Just(Top()),  #167 (line in Coconut source)
                3,  #168 (line in Coconut source)
                Just(Multirow.BigStrutsTop(6)),  #169 (line in Coconut source)
                CustomMeasure("*"),  #170 (line in Coconut source)
                Just(Pt(1)),  #171 (line in Coconut source)
                "x"),  #172 (line in Coconut source)
            r"\multirow[t]{3}[t6]{*}[1pt]{x}"), (  #174 (line in Coconut source)
            TabularX.tabularx(  #177 (line in Coconut source)
                CustomMeasure(textwidth),  #178 (line in Coconut source)
                nothing,  #179 (line in Coconut source)
                [NameColumn("X"), VerticalLine(), LeftColumn()],  #180 (line in Coconut source)
                "a" & raw("b")),  #181 (line in Coconut source)
            r"\begin{tabularx}{\textwidth{}}{X|l}a&b\end{tabularx}"), (  #183 (line in Coconut source)
            LongTable.longtable(Just(Top()), [LeftColumn(),], "a", LongTable.endhead),  #186 (line in Coconut source)
            r"\begin{longtable}[t]{l}a\endhead{}\end{longtable}"),  #187 (line in Coconut source)
        (LTableX.keepXColumns, r"\keepXColumns{}"),  #189 (line in Coconut source)
        (Bigstrut.bigstrutTop, r"\bigstrut[t]")]  #190 (line in Coconut source)
    assert rendered(cases) == expected(cases)  #192 (line in Coconut source)



def test_pages_and_languages():  #195 (line in Coconut source)
    settings = Fancy.defaultHdrSettings._replace(centerHeader=textbf("T"))  #196 (line in Coconut source)
    cases = [(  #197 (line in Coconut source)
            Fancy.applyHdrSettings(settings),  #199 (line in Coconut source)
            r"\usepackage{fancyhdr}\pagestyle{fancy}\lhead{}\chead{\textbf{T}}\rhead{}\lfoot{}"  #200 (line in Coconut source)
            + r"\cfoot{\thepage{}}\rfoot{}\renewcommand{\headrulewidth}{0.4pt}"  #201 (line in Coconut source)
            + r"\renewcommand{\footrulewidth}{0pt}"), (  #202 (line in Coconut source)
            Geometry.applyGeometry(  #205 (line in Coconut source)
                [Geometry.GPaper(A4()), Geometry.GCentered(), Geometry.GWidth(Cm(9))]),  #206 (line in Coconut source)
            r"\geometry{a4paper,centered,width=9cm}"),  #208 (line in Coconut source)
        (Babel.uselanguage(Babel.Spanish()), r"\usepackage[spanish]{babel}"), (  #210 (line in Coconut source)
            Babel.uselanguageconf(Babel.LangConf(Babel.English(), [Babel.German(),])),  #212 (line in Coconut source)
            r"\usepackage[main=english,german]{babel}"),  #213 (line in Coconut source)
        (Babel.foreignlanguage(Babel.French(), "oui"), r"\foreignlanguage[french]{oui}"),  #215 (line in Coconut source)
        (usepackage([Inputenc.utf8,], Inputenc.inputenc), r"\usepackage[utf8]{inputenc}"),  #216 (line in Coconut source)
        (Fontenc.useencoding([Fontenc.T1(),]), r"\usepackage[T1]{fontenc}"),  #217 (line in Coconut source)
        (Lscape.landscape("x"), r"\begin{landscape}x\end{landscape}"),  #218 (line in Coconut source)
        ((_coconut_op_U3c_U3e)(  #219 (line in Coconut source)
            Relsize.larger(Just(2)), Relsize.textsmaller(nothing, "x")),  #220 (line in Coconut source)
            r"\larger[2]\textsmaller{x}"), (  #221 (line in Coconut source)
            QRCode.qr(QRCode.defaultOptions, "https://a.b/#c%20"),  #224 (line in Coconut source)
            r"\qrcode[tight,link,level=M]{https://a.b/\#c\%20}")]  #225 (line in Coconut source)
    assert rendered(cases) == expected(cases)  #228 (line in Coconut source)



def test_acronyms():  #231 (line in Coconut source)
    declared, tex = Acronym.acro("TeX", "T", "long")  #232 (line in Coconut source)
    assert (  #233 (line in Coconut source)
        render((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(declared, Acronym.ac(tex)), Acronym.acl_(tex)))  #234 (line in Coconut source)
        == r"\acro{TeX}[T]{long}\ac{TeX}\acl*{TeX}")  #235 (line in Coconut source)

    @do  #238 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"LaTeXM": lambda: not TYPE_CHECKING and LaTeXM, "Unit": lambda: not TYPE_CHECKING and Unit})  #239 (line in Coconut source)
    async def body() -> LaTeXM[Unit]:  #239 (line in Coconut source)
        name = await Acronym.acroM_("API", "interface")  #240 (line in Coconut source)
        return textell(Acronym.acfp(name))  #241 (line in Coconut source)


    assert render(execLaTeXM(body())) == r"\acro{API}{interface}\acfp{API}"  #243 (line in Coconut source)



def test_trees():  #246 (line in Coconut source)
    t = Node(  #247 (line in Coconut source)
        Just("root"),  #248 (line in Coconut source)
        [Leaf("one"), Node(nothing, [Leaf("two"),]), Node(Just("three"), [])])  #249 (line in Coconut source)
    assert render(tree(textbf, t)) == (  #251 (line in Coconut source)
        r"\Tree [.{\textbf{root}} {\textbf{one}} [ {\textbf{two}} ] [.{\textbf{three}}  ] ]")  #252 (line in Coconut source)
    assert render(rendertree(Node(Just(0), [Leaf(1),]))) == r"\Tree [.{0} {1} ]"  #254 (line in Coconut source)



def test_tikz():  #257 (line in Coconut source)
    triangle = Cycle((_coconut_op_U2d_U3e_U2d)((_coconut_op_U2d_U3e_U2d)(Start(pointAtXY(0, 0)), pointAtXY(1, 0)), pointAtXY(0, 1)))  #258 (line in Coconut source)
    assert render(tikzpicture(draw(triangle))) == (  #259 (line in Coconut source)
        r"\begin{tikzpicture}\path[draw] (0,0) -- (1,0) -- (0,1) -- cycle ; \end{tikzpicture}")  #260 (line in Coconut source)
    assert (startingPoint(triangle), lastPoint(triangle), lastPoint(triangle.path)) == (  #262 (line in Coconut source)
        XYPoint(0, 0), XYPoint(0, 0), XYPoint(0, 1))  #263 (line in Coconut source)
    shapes = ((_coconut_op_U2d_U3e_U3e)((_coconut_op_U2d_U3e_U3e)(  #265 (line in Coconut source)
        draw(Rectangle(Start(pointAtXY(0, 0)), pointAt(Cm(1), Cm(2)))),  #266 (line in Coconut source)
        filldraw(Circle(Start(pointAtXY(1.5, 0.5)), 0.5))), ((_coconut_op_U3c_U3e)(  #267 (line in Coconut source)
        shade(Ellipse(Start(pointAtXYZ(3, 0.5, 1)), 1, 0.5)), emptytikz))))  #268 (line in Coconut source)
    assert render(scope([TWidth(Pt(1)), TScale(2)], shapes)) == (  #270 (line in Coconut source)
        r"\begin{scope}[line width=1pt,scale=2]\path[draw] (0,0) rectangle (1cm,2cm) ; "  #271 (line in Coconut source)
        + r"\path[fill,draw] (1.5,0.5) circle (0.5) ; \path[shade] (3,0.5,1) ellipse (1 and 0.5) ; "  #272 (line in Coconut source)
        + r"\end{scope}")  #273 (line in Coconut source)
    assert render(relPoint(relPoint_(pointAtXY(1, 2)))) == "++(1,2)"  #275 (line in Coconut source)



def test_path_builder():  #278 (line in Coconut source)
    @do  #279 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"PathBuilder": lambda: not TYPE_CHECKING and PathBuilder, "Unit": lambda: not TYPE_CHECKING and Unit})  #280 (line in Coconut source)
    async def steps() -> PathBuilder[Unit]:  #280 (line in Coconut source)
        await line(pointAtXY(1, 0))  #281 (line in Coconut source)
        await grid([GridStep(XYStep(0.5)),], relPoint(pointAtXY(2, 2)))  #282 (line in Coconut source)
        await node(textbf("x"))  #283 (line in Coconut source)
        return pcycle  #284 (line in Coconut source)


    assert render(bpath(pointAtXY(0, 0), steps())) == (  #286 (line in Coconut source)
        r"(0,0) -- (1,0) grid [step=0.5] ++(2,2) node[transform shape] {\textbf{x}} -- cycle")  #287 (line in Coconut source)



def test_long_paths():  #291 (line in Coconut source)
    path = bpath(pointAtXY(0, 0), mapM_(line, [pointAtXY(x, x) for x in range(3000)]))  #292 (line in Coconut source)
    assert render(path).count("--") == 3000  #293 (line in Coconut source)
    assert startingPoint(path) == XYPoint(0, 0)  #294 (line in Coconut source)



def test_figures():  #297 (line in Coconut source)
    figure = Simple.Scale(3, Simple.Figures([  #298 (line in Coconut source)
        Simple.RectangleFilled((0, 0), 1, 1),  #299 (line in Coconut source)
        Simple.Colored(  #300 (line in Coconut source)
            Simple.RGBColor(1, 2, 3),  #301 (line in Coconut source)
            Simple.Rotate(math.pi / 2, Simple.Text((0, 1.4), "it's"))),  #302 (line in Coconut source)
        Simple.Polygon([(0, 0), (1, 1)]),  #304 (line in Coconut source)
        Simple.Line([])]))  #305 (line in Coconut source)
    assert render(Simple.figuretikz(figure)) == (  #307 (line in Coconut source)
        r"\begin{scope}[scale=3]\path[fill] (0,0) rectangle ++(1,-1) ; "  #308 (line in Coconut source)
        + r"\begin{scope}[color={rgb,255:red,1;green,2;blue,3}]\begin{scope}[rotate=90]"  #309 (line in Coconut source)
        + r"\path[draw] (0,1.4) node[transform shape] {it's} ; \end{scope}\end{scope}"  #310 (line in Coconut source)
        + r"\path[draw] (0,0) -- (1,1) -- cycle ; \end{scope}")  #311 (line in Coconut source)
    assert Simple.pathImage(0.5, (0, 1), lambda t: (t, 2 * t)) == Simple.Line(  #313 (line in Coconut source)
        [(0, 0), (0.5, 1), (1, 2)])  #314 (line in Coconut source)



def test_citing_by_doi(tmp_path, monkeypatch):  #318 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #319 (line in Coconut source)
    (tmp_path / "library.bib").write_text(  #320 (line in Coconut source)
        "@article{doe1, doi={10.1/a}, title={X}} @misc{other, doi={10.1/b}}",  #321 (line in Coconut source)
        encoding="utf-8")  #322 (line in Coconut source)

    @do  #325 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ReferenceQueryT": lambda: not TYPE_CHECKING and ReferenceQueryT, "LaTeXT": lambda: not TYPE_CHECKING and LaTeXT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #326 (line in Coconut source)
    async def body() -> ReferenceQueryT[LaTeXT[IO, Unit], Unit]:  #326 (line in Coconut source)
        await fromLaTeX("As in ")  #327 (line in Coconut source)
        await textc(citeDOI("10.1/A", "Doe"))  #328 (line in Coconut source)
        await liftIO(putStr(""))  #329 (line in Coconut source)
        await textbf("and ", citeDOI("10.1/A", "Doe"), citeDOI("10.1/c", "Foo & Bar"))  #330 (line in Coconut source)
        return fromLaTeX(printbibliography)  #331 (line in Coconut source)


    doc = unIO(  #333 (line in Coconut source)
        execLaTeXT(documentWithDOIReferences(masterBibFile("library.bib"), body())))  #334 (line in Coconut source)
    bib, = [p for p in tmp_path.iterdir() if p.name != "library.bib"]  #336 (line in Coconut source)
    assert (  #337 (line in Coconut source)
        bib.read_text(encoding="utf-8")  #338 (line in Coconut source)
        == "@article{doe1,\n  doi = {10.1/a},\n  title = {X},\n}\n\n")  #339 (line in Coconut source)
    assert render(doc) == (  #341 (line in Coconut source)
        fr"\addbibresource{{{bib.name}}}\begin{{document}}As in \textcite{{doe1}}"  #342 (line in Coconut source)
        + r"\textbf{and \cite{doe1}\footnote{Foo \& Bar. DOI:10.1/c}}\printbibliography{}\end{document}")  #343 (line in Coconut source)
