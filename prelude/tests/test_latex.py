#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf56f6274

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_latex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""Tests for Text.LaTeX (the HaTeX package)."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)


from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import Unit  #7 (line in Coconut source)
from prelude import mapM_  #7 (line in Coconut source)
from prelude import mempty  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import putStr  #7 (line in Coconut source)
from prelude import sin  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #7 (line in Coconut source)
from prelude.base.classes import lift  #21 (line in Coconut source)
from prelude.base.classes import liftIO  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #23 (line in Coconut source)
from prelude.Control.Monad.State import evalStateT  #23 (line in Coconut source)
from prelude.Control.Monad.State import get  #23 (line in Coconut source)
from prelude.Control.Monad.State import modify  #23 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #24 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #24 (line in Coconut source)
from prelude.Numeric.LinearAlgebra import matrix  #25 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #26 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #26 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #26 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Text.LaTeX import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Base.Arbitrary")  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Text.LaTeX.Base.Arbitrary import *  # NOQA (all of it is tested)  #28 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #28 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Base.Parser")  # NOQA (all of it is tested)  #29 (line in Coconut source)
from prelude.Text.LaTeX.Base.Parser import *  # NOQA (all of it is tested)  #29 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #29 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #30 (line in Coconut source)
from prelude.Text.LaTeX.Base.Pretty import prettyLaTeX  #31 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import getBody  #32 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import getPreamble  #32 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import lookForCommand  #32 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import lookForEnv  #32 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import matchCommand  #32 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import texmap  #32 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Base.Warnings")  # NOQA (all of it is tested)  #40 (line in Coconut source)
from prelude.Text.LaTeX.Base.Warnings import *  # NOQA (all of it is tested)  #40 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (all of it is tested)  #40 (line in Coconut source)
import prelude.Text.LaTeX.Packages.AMSMath as M  #41 (line in Coconut source)


# Syntax and rendering:


def test_strs_are_escaped_and_raw_is_not():  #47 (line in Coconut source)
    assert render((_coconut_op_U3c_U3e)("50% & #1_a ~", textbf("$"))) == (  #48 (line in Coconut source)
        r"50\% \& \#1\_{}a \~{}\textbf{\$}")  #49 (line in Coconut source)
    assert render(raw("50% & 1")) == "50% & 1"  #51 (line in Coconut source)
    assert render((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)("a", raw("b")), "c")) == "abc"  #52 (line in Coconut source)



def test_laws():  #55 (line in Coconut source)
    assertProperty(  #56 (line in Coconut source)
        forAll(arbitraryLaTeX(False), lambda l: (_coconut_op_U3c_U3e)(mempty, l) == l and (_coconut_op_U3c_U3e)(l, mempty) == l))  #57 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (  #59 (line in Coconut source)
            _coconut.typing.Tuple[LaTeX, LaTeX, LaTeX])  #61 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((_coconut_op_U3c_U3e)(x, ((_coconut_op_U3c_U3e)(y, z))) == (_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(x, y)), z)) for [x, y, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #62 (line in Coconut source)
    else:  #59 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #59 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #59 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #59 (line in Coconut source)
                _coconut_match_set_name_z = _coconut.unmatched  #59 (line in Coconut source)
                x = _coconut.unmatched  #62 (line in Coconut source)
                y = _coconut.unmatched  #62 (line in Coconut source)
                z = _coconut.unmatched  #62 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y, z))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y, z))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #59 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #59 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_0[2]  #59 (line in Coconut source)
            if _coconut_match_kwargs:  #59 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y, z))', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)
            x = _coconut_match_set_name_x  #59 (line in Coconut source)
            y = _coconut_match_set_name_y  #59 (line in Coconut source)
            z = _coconut_match_set_name_z  #59 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #59 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y, z))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(x, ((_coconut_op_U3c_U3e)(y, z))) == (_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(x, y)), z)  #62 (line in Coconut source)

    assertProperty(  #59 (line in Coconut source)
        forAll(  #60 (line in Coconut source)
            arbitrary(_coconut.Annotated['(_coconut.tuple[LaTeX, LaTeX, LaTeX])', _coconut_type_expr_0]), (((lambda _coconut_lambda_arg_0: ([((_coconut_op_U3c_U3e)(  #61 (line in Coconut source)
            x, ((_coconut_op_U3c_U3e)(y, z))) == (_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(x, y)), z)) for [x, y, z] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))  #62 (line in Coconut source)



def test_arithmetic():  #67 (line in Coconut source)
    x = raw("x")  #68 (line in Coconut source)
    cases = [  #69 (line in Coconut source)
        (x + 1, "x+1"),  #70 (line in Coconut source)
        (1 - x, "1-x"),  #71 (line in Coconut source)
        (2 * x, "2x"),  #72 (line in Coconut source)
        (x / 2, r"\frac{x}{2}"),  #73 (line in Coconut source)
        (x**2, "{x}^{2}"),  #74 (line in Coconut source)
        (-x, "-x"),  #75 (line in Coconut source)
        (sin(x), r"\sin{}x")]  #76 (line in Coconut source)
    assert [render(l) for l, _ in cases] == [s for _, s in cases]  #78 (line in Coconut source)


# Commands:



def test_document():  #84 (line in Coconut source)
    doc = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #85 (line in Coconut source)
        documentclass([a4paper, FontSize(Pt(11))], article),  #86 (line in Coconut source)
        usepackage([utf8,], "inputenc")),  #87 (line in Coconut source)
        title("A title")),  #88 (line in Coconut source)
        document(  #89 (line in Coconut source)
            maketitle,  #90 (line in Coconut source)
            section("One"),  #91 (line in Coconut source)
            "Look at ",  #92 (line in Coconut source)
            ref("t"),  #93 (line in Coconut source)
            itemize(item(nothing), "a", item(Just("b")), "c"))))  #94 (line in Coconut source)
    assert render(doc) == (  #97 (line in Coconut source)
        r"\documentclass[a4paper,11pt]{article}\usepackage[utf8]{inputenc}"  #98 (line in Coconut source)
        + r"\title{A title}\begin{document}\maketitle{}\section{One}Look at "  #99 (line in Coconut source)
        + r"\ref{t}\begin{itemize}\item a\item[b]c\end{itemize}\end{document}")  #100 (line in Coconut source)
    assert getBody(doc) == Just(((lookForEnv)("document", doc))[0][1])  #102 (line in Coconut source)
    assert render(getPreamble(doc)).endswith(r"\title{A title}")  #103 (line in Coconut source)



utf8 = raw("utf8")  #106 (line in Coconut source)


def test_tables():  #109 (line in Coconut source)
    assert render(  #110 (line in Coconut source)
        tabular(nothing, [RightColumn(), VerticalLine(), LeftColumn()], ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #111 (line in Coconut source)
            textbf("n") & "value", lnbk), hline), (1 & textbf(2)))))  #112 (line in Coconut source)
        ) == (  #114 (line in Coconut source)
        r"\begin{tabular}{r|l}\textbf{n}&value\\[0em]\hline 1&\textbf{2}\end{tabular}")  #115 (line in Coconut source)
    assert render(matrixTabular(map(textbf, ["x", "y"]), [[1, 2.5], [Fraction(1, 2), "z"]])) == (  #117 (line in Coconut source)
        r"\begin{tabular}{|c|c|}\hline \textbf{x}&\textbf{y}\\[0em]\hline 1&2.5\\[0em]\hline "  #118 (line in Coconut source)
        + r"\frac{1}{2}&z\\[0em]\hline \end{tabular}")  #119 (line in Coconut source)



def test_comments():  #123 (line in Coconut source)
    assert render((_coconut_op_U3c_U3e)((commented)("text", "one\ntwo"), "more")) == "text%one\n%two\nmore"  #124 (line in Coconut source)



def test_texy():  #127 (line in Coconut source)
    cases = [  #128 (line in Coconut source)
        ((2, 3), r"\left(2,3\right)"),  #129 (line in Coconut source)
        ([True, False], r"\left[True,False\right]"),  #130 (line in Coconut source)
        ((Fraction(1, 2), 2.5), r"\left(\frac{1}{2},2.5\right)"),  #131 (line in Coconut source)
        ("a_b", r"a\_{}b"), (  #132 (line in Coconut source)
            matrix(2, [1, 2, 3, 4]),  #134 (line in Coconut source)
            r"\begin{pmatrix}1.0&2.0\\[0em]3.0&4.0\\[0em]\end{pmatrix}")]  #135 (line in Coconut source)
    assert [render(texy(x)) for x, _ in cases] == [s for _, s in cases]  #138 (line in Coconut source)



def test_accents_and_math():  #141 (line in Coconut source)
    assert render(M.math((M.superscript)("a", 2))) == "${a}^{2}$"  #142 (line in Coconut source)
    assert render(M.equation((M.atMost)(M.alpha, 1))) == (  #143 (line in Coconut source)
        r"\begin{equation}\alpha{}\leq{}1\end{equation}")  #144 (line in Coconut source)



def test_changing_latex():  #148 (line in Coconut source)
    l: T.Any = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(section("One"), "text"), emph(section("Two")))  #149 (line in Coconut source)
    assert [render(arg) for args in lookForCommand("section", l) for arg in args] == [  #150 (line in Coconut source)
        "{One}", "{Two}"]  #151 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _coconut_lambda_1(x: T.Any) -> LaTeX:  #155 (line in Coconut source)
        return _coconut_tail_call_of(TeXRaw)(x.text.upper())  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #153 (line in Coconut source)
        lambda: {"T": lambda: T, "LaTeX": lambda: LaTeX})  #155 (line in Coconut source)



    shouted = texmap(  #153 (line in Coconut source)
        (_coconut_complex_partial(isinstance, {1: TeXRaw}, 2, ())), (_coconut_lambda_1),  #154 (line in Coconut source)
        l)  #156 (line in Coconut source)
    assert render(shouted) == r"\section{ONE}TEXT\emph{\section{TWO}}"  #158 (line in Coconut source)
    assert len(matchCommand((_coconut_complex_partial(_coconut.operator.eq, {1: "emph"}, 2, ())), l)) == 1  #159 (line in Coconut source)


# The monad:



def test_do_notation():  #165 (line in Coconut source)
    @do  #166 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"LaTeXT": lambda: not TYPE_CHECKING and LaTeXT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #167 (line in Coconut source)
    async def body() -> LaTeXT[IO, Unit]:  #167 (line in Coconut source)
        await section("One")  #168 (line in Coconut source)
        await liftIO(putStr(""))  #169 (line in Coconut source)
        await fromLaTeX("text")  #170 (line in Coconut source)
        await textbf(inner())  #171 (line in Coconut source)
        return lift(IO(lambda: ()))  #172 (line in Coconut source)


    @do  #174 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"LaTeXT": lambda: not TYPE_CHECKING and LaTeXT, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #175 (line in Coconut source)
    async def inner() -> LaTeXT[IO, Unit]:  #175 (line in Coconut source)
        await fromLaTeX("a&")  #176 (line in Coconut source)
        return textell(emph("b"))  #177 (line in Coconut source)


    assert render(unIO(execLaTeXT(document(body())))) == (  #179 (line in Coconut source)
        r"\begin{document}\section{One}text\textbf{a\&\emph{b}}\end{document}")  #180 (line in Coconut source)



def test_actions_are_latex_too():  #184 (line in Coconut source)
    m = textell("y")  #185 (line in Coconut source)
    assert render(execLaTeXM(m + 1)) == "y+1"  #186 (line in Coconut source)
    assert render(execLaTeXM(1 / m)) == r"\frac{1}{y}"  #187 (line in Coconut source)
    assert render(execLaTeXM((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)("a", m), "b"))) == "ayb"  #188 (line in Coconut source)
    assert render(execLaTeXM(m & "b")) == "y&b"  #189 (line in Coconut source)
    assert render(execLaTeXM(mapM_(textbf, ["a", "b"]))) == r"\textbf{a}\textbf{b}"  #190 (line in Coconut source)



def test_under_another_transformer():  #193 (line in Coconut source)
    @do  #194 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "LaTeXT": lambda: not TYPE_CHECKING and LaTeXT, "Identity": lambda: not TYPE_CHECKING and Identity, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #195 (line in Coconut source)
    async def counted() -> StateT[int, LaTeXT[Identity, T.Any], Unit]:  #195 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #196 (line in Coconut source)
        n = await get  #197 (line in Coconut source)
        await section(str(n))  #198 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #199 (line in Coconut source)
        n_ = await get  #200 (line in Coconut source)
        return fromLaTeX(str(n_))  #201 (line in Coconut source)


    assert render(execLaTeXM(evalStateT(counted(), 0))) == r"\section{1}2"  #203 (line in Coconut source)



def test_warnings():  #206 (line in Coconut source)
    l = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #207 (line in Coconut source)
        ref("missing"),  #208 (line in Coconut source)
        label("unused")),  #209 (line in Coconut source)
        label("twice")),  #210 (line in Coconut source)
        label("twice")),  #211 (line in Coconut source)
        ref("twice")))  #212 (line in Coconut source)
    warnings = check(checkAll, l)  #214 (line in Coconut source)
    assert UnusedLabel("unused") in warnings  #215 (line in Coconut source)
    assert UndefinedLabel("missing") in warnings  #216 (line in Coconut source)
    assert NoClassSelected() in warnings and NoDocumentInserted() in warnings  #217 (line in Coconut source)
    assert runIdentity(execLaTeXTWarn(textell(l))) == (l, warnings)  #218 (line in Coconut source)


# The parser (the first files are from HaTeX's own tests):



_FILES = [  #224 (line in Coconut source)
    r"""\documentclass{article}

\newenvironment{foo}{\begin{center}}{\end{center}}

\begin{document}

\end{document}""",  #231 (line in Coconut source)
    r"""\documentclass{article}
\usepackage{amsmath}

\begin{document}

$A \\cap [j_n, \\omega)$

\end{document}""",  #239 (line in Coconut source)
    r"""\documentclass{article}
\begin{document}

\section{Math formulae}

$\lambda (2+2) = 4$

\[\lambda (2+2) = 4\]

\(\lambda (2+2) = 4\)

\begin{displaymath}
\lambda (2+2) = 4
\end{displaymath}
\end{document}
""",  #255 (line in Coconut source)
    r"""
\documentclass{article}

\begin{document}

Interval: $[0,1)$.

\end{document}
""",  #264 (line in Coconut source)
    r"""\documentclass{article}
\begin{document}
Let $x \in[0,1)$ be a number.
\end{document}
""",  #269 (line in Coconut source)
    r"""\documentclass{article}
\begin{document}
\begin{verbatim}
$ ls
$ cd directory
$ emacs file
\end{verbatim}
\end{document}
""",  #278 (line in Coconut source)
    "\\documentclass{article}\n\\begin{document}\nHello % comment\n\\end{document}\n",  #279 (line in Coconut source)
    "\\(\\int_0^1 x\\,dx\\) \\[a\\] $b$ $$c$$\n",  #280 (line in Coconut source)
    "\\begin{a}[x]{y}\\begin{b}z\\end{b}\\end{a}",  #281 (line in Coconut source)
    "a\\\\[1em] b\\\\* c\\\\[2pt]",  #282 (line in Coconut source)
    "\\cmd<1->[a,b]{c} \\% \\item",  #283 (line in Coconut source)
    "\\begin{verbatim}\n\\foo{ $ % \n\\end{verbatim}",  #284 (line in Coconut source)
    "{\\bf bold} ''quotes''"]  #285 (line in Coconut source)


def test_parse():  #289 (line in Coconut source)
    rendered = [render(parseLaTeX(s).x) for s in _FILES]  #290 (line in Coconut source)
    # (a line break always has its space after it, in case what's next is a [ or a *)
    assert [  #292 (line in Coconut source)
        s == t or "[0em]" in s and s.replace("[0em]", "") == t  #293 (line in Coconut source)
        for s, t in zip(rendered, _FILES)  #294 (line in Coconut source)
        ] == [True,] * len(_FILES)  #295 (line in Coconut source)
    assert [render(parseLaTeX(s).x) for s in rendered] == rendered  #296 (line in Coconut source)
    assert (isinstance)(parseLaTeX("{a"), Left)  #297 (line in Coconut source)
    assert parseLaTeX(r"\textbf{a}b") == Right((_coconut_op_U3c_U3e)(textbf("a"), "b"))  #298 (line in Coconut source)



def test_whatever_is_rendered_can_be_parsed():  #301 (line in Coconut source)
    assertProperty(  #302 (line in Coconut source)
        forAll(arbitraryLaTeX(False), lambda l: (isinstance)(parseLaTeX(render(l)), Right)))  #303 (line in Coconut source)



def test_pretty():  #307 (line in Coconut source)
    assert prettyLaTeX((_coconut_op_U3c_U3e)(section("One"), document("text"))) == (  #308 (line in Coconut source)
        "\\section{One} \n\\begin{document}     text\n\\end{document} ")  #309 (line in Coconut source)


# A file:



def test_files(tmp_path):  #316 (line in Coconut source)
    path = str(tmp_path / "x.tex")  #317 (line in Coconut source)
    unIO(renderFile(path, textbf("ä")))  #318 (line in Coconut source)
    assert unIO(readFileTex(path)) == r"\textbf{ä}"  #319 (line in Coconut source)
