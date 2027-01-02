#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa282251a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/AMSMath.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.AMSMath (the HaTeX package): math, with everything in
prelude.Text.LaTeX.Base.Math too, such as symbols and Greek letters.

    align_([x & (1 `equals` y), ...])
    pmatrix(nothing, [[1, 2], [3, 4]])

Matrices are any rows, or a Matrix of prelude.Numeric.LinearAlgebra.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.Data.Maybe import maybe  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.LaTeX.Base.Math")  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Math import *  # NOQA (re-exported)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #15 (line in Coconut source)
import prelude.Text.LaTeX.Base.Math as _Math  #16 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import comm0  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command2  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import environment  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inside  #17 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import cells  #18 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import lnbk  #18 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEnv  #19 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #20 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import HPos  #21 (line in Coconut source)
from prelude.Text.LaTeX.Base.Texy import texy  #22 (line in Coconut source)


#: amsmath :: PackageName
amsmath = "amsmath"  #26 (line in Coconut source)

#: eqref :: LaTeXC l => l -> l
eqref = command("eqref")  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _lines(name: str, ls: _coconut.typing.Iterable[T.Any]) -> T.Any:  #32 (line in Coconut source)
    return _coconut_tail_call_of(liftListL)(  #32 (line in Coconut source)
        (lambda ls: TeXEnv(name, (), reduce(lambda above, below: joined([above, lnbk, below]), ls))),  #33 (line in Coconut source)
        ls)  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #32 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def align(ls: _coconut.typing.Iterable[Inside]) -> T.Any:  #38 (line in Coconut source)
    """
    align :: LaTeXC l => [l] -> l
    -- equations, each in a line, where & is before the place to align
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("align", ls)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def align_(ls: _coconut.typing.Iterable[Inside]) -> T.Any:  #46 (line in Coconut source)
    """
    align_ :: LaTeXC l => [l] -> l
    -- the same, without numbers
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(_lines)("align*", ls)  #51 (line in Coconut source)


#: cases :: LaTeXC l => l -> l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(align_)  #46 (line in Coconut source)


cases = environment("cases")  #55 (line in Coconut source)

#: tfrac :: LaTeXC l => l -> l -> l
tfrac = command2("tfrac")  #58 (line in Coconut source)

#: ddot, dddot, text :: LaTeXC l => l -> l
ddot = command("ddot")  #61 (line in Coconut source)
dddot = command("dddot")  #62 (line in Coconut source)
text = command("text")  #63 (line in Coconut source)


# Matrices:


@_coconut_tco  #69 (line in Coconut source)
def matrix2tex(rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #69 (line in Coconut source)
    """
    matrix2tex :: (Texy a, LaTeXC l) => Matrix a -> l
    -- only the cells
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(joined)((l for row in rows for l in (cells(map(texy, row)), lnbk)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matrix2tex)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _matrix(name: str, pos: Maybe[HPos], rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #77 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #77 (line in Coconut source)
        TeXEnv(name, (), matrix2tex(rows)),  #78 (line in Coconut source)
        lambda p: TeXEnv(name + "*", (OptArg(rendertex(p)),), matrix2tex(rows)),  #79 (line in Coconut source)
        pos)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matrix)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def pmatrix(pos: Maybe[HPos], rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #84 (line in Coconut source)
    """
    pmatrix :: (Texy a, LaTeXC l) => Maybe HPos -> Matrix a -> l
    -- between parentheses; the position is for its columns, which takes the mathtools package
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_matrix)("pmatrix", pos, rows)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pmatrix)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def bmatrix(pos: Maybe[HPos], rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #92 (line in Coconut source)
    """
    bmatrix :: (Texy a, LaTeXC l) => Maybe HPos -> Matrix a -> l
    -- between square brackets; the position is for its columns, which takes the mathtools package
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_matrix)("bmatrix", pos, rows)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmatrix)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def b2matrix(pos: Maybe[HPos], rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #100 (line in Coconut source)
    """
    b2matrix :: (Texy a, LaTeXC l) => Maybe HPos -> Matrix a -> l
    -- between braces; the position is for its columns, which takes the mathtools package
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_matrix)("Bmatrix", pos, rows)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(b2matrix)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def vmatrix(pos: Maybe[HPos], rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #108 (line in Coconut source)
    """
    vmatrix :: (Texy a, LaTeXC l) => Maybe HPos -> Matrix a -> l
    -- between lines; the position is for its columns, which takes the mathtools package
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(_matrix)("vmatrix", pos, rows)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vmatrix)  #108 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def v2matrix(pos: Maybe[HPos], rows: _coconut.typing.Iterable[_coconut.typing.Iterable[T.Any]]) -> LaTeX:  #116 (line in Coconut source)
    """
    v2matrix :: (Texy a, LaTeXC l) => Maybe HPos -> Matrix a -> l
    -- between double lines; the position is for its columns, which takes the mathtools package
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_matrix)("Vmatrix", pos, rows)  #121 (line in Coconut source)


# Spaces:


#: thinspace, medspace, ... :: LaTeXC l => l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(v2matrix)  #116 (line in Coconut source)


thinspace = comm0(",")  #128 (line in Coconut source)
medspace = comm0(":")  #129 (line in Coconut source)
thickspace = comm0(";")  #130 (line in Coconut source)
negspace = comm0("!")  #131 (line in Coconut source)
space = comm0(" ")  #132 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "align",  #136 (line in Coconut source)
    "align_",  #137 (line in Coconut source)
    "amsmath",  #138 (line in Coconut source)
    "b2matrix",  #139 (line in Coconut source)
    "bmatrix",  #140 (line in Coconut source)
    "cases",  #141 (line in Coconut source)
    "dddot",  #142 (line in Coconut source)
    "ddot",  #143 (line in Coconut source)
    "eqref",  #144 (line in Coconut source)
    "matrix2tex",  #145 (line in Coconut source)
    "medspace",  #146 (line in Coconut source)
    "negspace",  #147 (line in Coconut source)
    "pmatrix",  #148 (line in Coconut source)
    "space",  #149 (line in Coconut source)
    "text",  #150 (line in Coconut source)
    "tfrac",  #151 (line in Coconut source)
    "thickspace",  #152 (line in Coconut source)
    "thinspace",  #153 (line in Coconut source)
    "v2matrix",  #154 (line in Coconut source)
    "vmatrix"]  #155 (line in Coconut source)
__all__.extend(_Math.__all__)  # NOQA (re-exported; pyright reads this form)  #157 (line in Coconut source)
