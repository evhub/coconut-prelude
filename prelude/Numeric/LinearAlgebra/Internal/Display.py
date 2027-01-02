#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe98ad4c8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Numeric/LinearAlgebra/Internal/Display.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Showing matrices with a few digits, and reading and writing them as files of numbers.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import putStr  #7 (line in Coconut source)
from prelude.base.io import readFile  #7 (line in Coconut source)
from prelude.base.io import writeFile  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Control.Exception import try_  #9 (line in Coconut source)
from prelude.Data.Either import either  #10 (line in Coconut source)
from prelude.Numeric import showFFloat  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Algorithms import norm_Inf  #12 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Algorithms import peps  #12 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cols  #13 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import flatten_  #13 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Matrix  #13 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import matrix  #13 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import roundVector  #13 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import rows  #13 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import table  #13 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Vector  #13 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def _fixed(d: int, x: float) -> str:  #25 (line in Coconut source)
    """A float with d digits after the point."""  #26 (line in Coconut source)
    return _coconut_tail_call_of(showFFloat(Just(d), x))("")  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixed)  #25 (line in Coconut source)


def _sizes(m: Matrix[T.Any]) -> str:  #30 (line in Coconut source)
    return f"{rows(m)}x{cols(m)}"  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sizes)  #30 (line in Coconut source)


def _lines(xs: _coconut.typing.Iterable[str]) -> str:  #33 (line in Coconut source)
    """Haskell's unlines."""  #34 (line in Coconut source)
    return "".join([x + "\n" for x in xs])  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #33 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def format_(sep: str, func: _coconut.typing.Callable[[T.Any], str], m: Matrix[T.Any]) -> str:  #38 (line in Coconut source)
    """
    format :: Element t => String -> (t -> String) -> Matrix t -> String
    -- a matrix's elements as func shows them, in columns with sep between them
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(_lines)(table(sep, [[func(x) for x in xs] for xs in m.elements]))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(format_)  #38 (line in Coconut source)


def _looks_like_int(x: float) -> bool:  #46 (line in Coconut source)
    return float(x).is_integer() and abs(x) < 1e7  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_looks_like_int)  #46 (line in Coconut source)


def dispf(d: int, m: Matrix[float]) -> str:  #49 (line in Coconut source)
    """
    dispf :: Int -> Matrix Double -> String
    -- with d digits after the points, unless all of the elements are whole
    """  #53 (line in Coconut source)
    _coconut_where_whole_0 = (  #55 (line in Coconut source)
        (all)(  #59 (line in Coconut source)
        (map)(_looks_like_int,  #58 (line in Coconut source)
        (flatten_)(m))))  #57 (line in Coconut source)


    return _sizes(m) + "\n" + format_("  ", _coconut_partial(_fixed, 0 if _coconut_where_whole_0 else d), m)  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispf)  #49 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def disp(d: int, m: Matrix[float]) -> IO[Unit]:  #63 (line in Coconut source)
    """
    disp :: Int -> Matrix Double -> IO ()
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(dispf(d, m))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disp)  #63 (line in Coconut source)


def disps(d: int, m: Matrix[float]) -> str:  #70 (line in Coconut source)
    """
    disps :: Int -> Matrix Double -> String
    -- with a power of ten for all of the elements
    """  #74 (line in Coconut source)
    found = flatten_(m)  #75 (line in Coconut source)
    greatest = max(_coconut.map(abs, found), default=0.0)  #76 (line in Coconut source)
    o = len(str(int(greatest))) - 1 if greatest >= 1 else _exponent(greatest)  #77 (line in Coconut source)
    shown = format_(" ", (lambda x: _fixed(d, x / 10.0**o).rjust(d + 3)), m)  #78 (line in Coconut source)
    return f"{_sizes(m)}  E{o}\n{shown}"  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disps)  #70 (line in Coconut source)


def _exponent(x: float) -> int:  #82 (line in Coconut source)
    """The power of ten of a number less than 1."""  #83 (line in Coconut source)
    return int(f"{x:e}".split("e")[1]) if x else 0  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exponent)  #82 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _show_complex(d: int, z: complex) -> str:  #87 (line in Coconut source)
    """A complex number with d digits after the points, without what's zero or one."""  #88 (line in Coconut source)
    shown = lambda x: _fixed(0 if _looks_like_int(x) else d, x)  #89 (line in Coconut source)
    a, b = z.real, z.imag  #90 (line in Coconut source)
    unit = "-" if b < 0 else ""  #91 (line in Coconut source)
    if not a and not b:  #94 (line in Coconut source)
        return "0"  #93 (line in Coconut source)
    if not b:  #96 (line in Coconut source)
        return _coconut_tail_call_of(shown)(a)  #96 (line in Coconut source)
    return unit + "i" if not a and abs(b) == 1 else shown(b) + "i" if not a else shown(a) + (unit or "+") + "i" if abs(b) == 1 else shown(a) + ("" if b < 0 else "+") + shown(b) + "i"  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_complex)  #87 (line in Coconut source)


def dispcf(d: int, m: Matrix[complex]) -> str:  #107 (line in Coconut source)
    """
    dispcf :: Int -> Matrix (Complex Double) -> String
    """  #110 (line in Coconut source)
    return _sizes(m) + "\n" + format_("  ", _coconut_partial(_show_complex, d), m)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispcf)  #107 (line in Coconut source)


def vecdisp(func: _coconut.typing.Callable[[Matrix[T.Any]], str], v: Vector[T.Any]) -> str:  #114 (line in Coconut source)
    """
    vecdisp :: Element t => (Matrix t -> String) -> Vector t -> String
    -- a vector, from a function that shows a matrix, such as vecdisp(dispf$(2), v)
    """  #118 (line in Coconut source)
    _coconut_where___0, *_coconut_where_found_0 = func(Matrix((tuple(v),), len(v))).splitlines()  #120 (line in Coconut source)


    return f"{len(v)} |> {' '.join([line.strip() for line in _coconut_where_found_0])}\n"  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(vecdisp)  #114 (line in Coconut source)


def latexFormat(kind: str, shown: str) -> str:  #123 (line in Coconut source)
    """
    latexFormat :: String -> String -> String
    -- what dispf or dispcf shows, as LaTeX, in an environment such as "bmatrix"
    """  #127 (line in Coconut source)
    lines = [" & ".join(line.split()) for line in shown.splitlines()[1:]]  #128 (line in Coconut source)
    return f"\\begin{{{kind}}}\n" + _lines("\n\\\\\n".join(lines).split("\n")) + (  #129 (line in Coconut source)
        f"\\end{{{kind}}}")  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(latexFormat)  #123 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _sparsely(zero: str, after: str, n: int, m: Matrix[float]) -> str:  #134 (line in Coconut source)
    """A matrix whose zeros are shown as something else, and whose whole numbers have no digits."""  #135 (line in Coconut source)
    v = flatten_(m)  #136 (line in Coconut source)
    nearest = roundVector(v)  #137 (line in Coconut source)
    whole = not v or norm_Inf(v - nearest) < 2 * peps * norm_Inf(v)  #138 (line in Coconut source)
    shown = lambda x: (  #139 (line in Coconut source)
        (zero if abs(x) < 0.5 else _fixed(0, x))  #140 (line in Coconut source)
        if whole  #141 (line in Coconut source)
        else zero + after  #142 (line in Coconut source)
        if abs(x) < 2 * peps  #143 (line in Coconut source)
        else _fixed(0, x) + "." + " " * n  #144 (line in Coconut source)
        if abs(round(x) - x) / abs(x) < 2 * peps  #145 (line in Coconut source)
        else _fixed(n, x))  #146 (line in Coconut source)
    return _coconut_tail_call_of(format_)("  ", shown, m)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sparsely)  #134 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def dispDots(n: int, m: Matrix[float]) -> IO[Unit]:  #151 (line in Coconut source)
    """
    dispDots :: Int -> Matrix Double -> IO ()
    -- with dots for the zeros
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(_sparsely(".", " " * n, n, m))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispDots)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def dispBlanks(n: int, m: Matrix[float]) -> IO[Unit]:  #159 (line in Coconut source)
    """
    dispBlanks :: Int -> Matrix Double -> IO ()
    -- with blanks for the zeros
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(_sparsely("", "", n, m))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispBlanks)  #159 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def dispShort(maxr: int, maxc: int, dec: int, m: Matrix[float]) -> IO[Unit]:  #167 (line in Coconut source)
    """
    dispShort :: Int -> Int -> Int -> Matrix Double -> IO ()
    -- with at most maxr rows and maxc columns, and dots for the rest
    """  #171 (line in Coconut source)

    def kept(n: int, most: int) -> _coconut.typing.Sequence[int]:  #173 (line in Coconut source)
        return (range(n) if n <= most else [*range(most - 3), n - 2, n - 1])  #174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(kept, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut})  #173 (line in Coconut source)


    found = [  #177 (line in Coconut source)
        [_fixed(dec, m.elements[i][j]) for j in kept(cols(m), maxc)]  #178 (line in Coconut source)
        for i in kept(rows(m), maxr)]  #179 (line in Coconut source)
    widths = [max(_coconut.map(len, column)) for column in zip(*found)]  #181 (line in Coconut source)
    padded = [[x.rjust(n) for x, n in zip(line, widths)] for line in found]  #182 (line in Coconut source)
    lines = [  #183 (line in Coconut source)
        "  ".join(line)  #184 (line in Coconut source)
        if cols(m) <= maxc  #185 (line in Coconut source)
        else "  ".join(line[:maxc - 3]) + "  .. " + "  ".join(line[maxc - 3:])  #186 (line in Coconut source)
        for line in padded]  #187 (line in Coconut source)
    dots = ["".join([":" if c == "." else " " for c in lines[0]]),] if lines else []  #189 (line in Coconut source)
    shown = (  #190 (line in Coconut source)
        lines  #191 (line in Coconut source)
        if rows(m) <= maxr  #192 (line in Coconut source)
        else [*lines[:maxr - 3], *dots, *lines[maxr - 3:]])  #193 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(f"{_sizes(m)}\n{_lines(shown)}")  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dispShort)  #167 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def saveMatrix(path: str, fmt: str, m: Matrix[float]) -> IO[Unit]:  #198 (line in Coconut source)
    """
    saveMatrix :: FilePath -> String -> Matrix Double -> IO ()
    -- a line of numbers for each row, in a format such as "%g" or "%.2f"
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, _lines((" ".join([fmt % x for x in xs]) for xs in m.elements)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveMatrix)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _parsed(path: str, text: str) -> Matrix[float]:  #206 (line in Coconut source)
    """A matrix from lines of numbers."""  #207 (line in Coconut source)
    width = next((len(line.split()) for line in text.splitlines() if line.strip()), 0)  #208 (line in Coconut source)
    found = [*map(float, text.split()),]  #209 (line in Coconut source)
    if width and len(found) % width:  #210 (line in Coconut source)
        raise ValueError(  #211 (line in Coconut source)
            f"loadMatrix: {len(found)} elements and {width} columns in file {path}")  #212 (line in Coconut source)
    return _coconut_tail_call_of(matrix)(width, found)  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #206 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def loadMatrix(path: str) -> IO[Matrix[float]]:  #217 (line in Coconut source)
    """
    loadMatrix :: FilePath -> IO (Matrix Double)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(_coconut_partial(_parsed, path))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadMatrix)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def loadMatrix_(path: str) -> IO[Maybe[Matrix[float]]]:  #224 (line in Coconut source)
    """
    loadMatrix' :: FilePath -> IO (Maybe (Matrix Double))
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(try_(loadMatrix(path)).__fmap__)(_coconut_lambda_partial(either, (lambda _: nothing), Just))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadMatrix_)  #224 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "disp",  #232 (line in Coconut source)
    "dispBlanks",  #233 (line in Coconut source)
    "dispcf",  #234 (line in Coconut source)
    "dispDots",  #235 (line in Coconut source)
    "dispf",  #236 (line in Coconut source)
    "disps",  #237 (line in Coconut source)
    "dispShort",  #238 (line in Coconut source)
    "format_",  #239 (line in Coconut source)
    "latexFormat",  #240 (line in Coconut source)
    "loadMatrix",  #241 (line in Coconut source)
    "loadMatrix_",  #242 (line in Coconut source)
    "saveMatrix",  #243 (line in Coconut source)
    "vecdisp"]  #244 (line in Coconut source)
