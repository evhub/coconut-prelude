#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe39765e9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Factorization.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Factorization (the diagrams-contrib package): pictures of
numbers, as dots arranged by their prime factors
(https://mathlesstraveled.com/2012/10/05/factorization-diagrams/).

    factorDiagram(3 * 5 * 7)
    fdGridList(6)   # all of those from 1 to 36
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
import math as _math  #11 (line in Coconut source)

from prelude.Data.Colour import blend  #13 (line in Coconut source)
from prelude.Data.Colour import Colour  #13 (line in Coconut source)
from prelude.Data.Colour.Names import black  #14 (line in Coconut source)
from prelude.Data.Colour.Names import blue  #14 (line in Coconut source)
from prelude.Data.Colour.Names import brown  #14 (line in Coconut source)
from prelude.Data.Colour.Names import gray  #14 (line in Coconut source)
from prelude.Data.Colour.Names import green  #14 (line in Coconut source)
from prelude.Data.Colour.Names import orange  #14 (line in Coconut source)
from prelude.Data.Colour.Names import purple  #14 (line in Coconut source)
from prelude.Data.Colour.Names import red  #14 (line in Coconut source)
from prelude.Data.Colour.Names import white  #14 (line in Coconut source)
from prelude.Data.Colour.Names import yellow  #14 (line in Coconut source)
from prelude.base.classes import mconcat  #26 (line in Coconut source)
from prelude.Diagrams.Attributes import lineWidth  #27 (line in Coconut source)
from prelude.Diagrams.Attributes import none  #27 (line in Coconut source)
from prelude.Diagrams.Core.Types import atop  #28 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #28 (line in Coconut source)
from prelude.Diagrams.Path import toPath  #29 (line in Coconut source)
from prelude.Diagrams.Size import sized  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import centerX  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import centerXY  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Align import centerY  #31 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import fillColor  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Attributes import lineColor  #32 (line in Coconut source)
from prelude.Diagrams.TwoD.Combinators import hcat  #33 (line in Coconut source)
from prelude.Diagrams.TwoD.Combinators import strutX  #33 (line in Coconut source)
from prelude.Diagrams.TwoD.Combinators import strutY  #33 (line in Coconut source)
from prelude.Diagrams.TwoD.Combinators import vcat  #33 (line in Coconut source)
from prelude.Diagrams.TwoD.Ellipse import circle  #34 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import clipBy  #35 (line in Coconut source)
from prelude.Diagrams.TwoD.Path import stroke  #35 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import polygon  #36 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolygonOpts  #36 (line in Coconut source)
from prelude.Diagrams.TwoD.Polygons import PolyRegular  #36 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import rect  #37 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import square  #37 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import dims2D  #38 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import height  #38 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import width  #38 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import reflectY  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import rotateBy  #39 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import translateY  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def primeLayout(colors: _coconut.typing.Sequence[Colour], p: int, d: QDiagram) -> QDiagram:  #42 (line in Coconut source)
    """
    primeLayout :: [Colour Double] -> Integer -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- p copies of d: two beside each other, or any other number around a
    --  polygon, whose color shows the number
    """  #47 (line in Coconut source)
    w, h = width(d), height(d)  #48 (line in Coconut source)
    if p == 2:  #49 (line in Coconut source)
        if w >= h:  #52 (line in Coconut source)
            return _coconut_tail_call_of(centerY)(vcat([d, strutY(h / 3), reflectY(d)]))  #51 (line in Coconut source)
        return _coconut_tail_call_of(centerX)(hcat([d, strutX(w / 3), d]))  #53 (line in Coconut source)
    r = max(w, h) * 0.75 / _math.sin(_math.pi / p)  #55 (line in Coconut source)
    moved = translateY(r, d)  #56 (line in Coconut source)
    return _coconut_tail_call_of(atop)(  #57 (line in Coconut source)
        mconcat([rotateBy(n / p, moved) for n in range(p)]),  #58 (line in Coconut source)
        colorBars(colors, p, polygon(PolygonOpts(PolyRegular(p, r)))))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(primeLayout)  #42 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def colorBars(colors: _coconut.typing.Sequence[Colour], p: int, poly: T.Any) -> QDiagram:  #63 (line in Coconut source)
    """
    colorBars :: [Colour Double] -> Integer -> Path V2 n -> QDiagram b V2 n Any
    -- a polygon with the color of a prime up to 11, or with a bar for each digit
    --  of a larger one
    """  #68 (line in Coconut source)
    path = toPath(poly)  #69 (line in Coconut source)
    if p <= 11:  #70 (line in Coconut source)
        return _coconut_tail_call_of((lineWidth))(none,  #71 (line in Coconut source)
            (fillColor)(colors[p % 10],  #73 (line in Coconut source)
            stroke(path)))  #72 (line in Coconut source)
    digits = [colors[int(digit)] for digit in str(p)]  #76 (line in Coconut source)
    w, h = width(path) / len(digits), height(path)  #77 (line in Coconut source)
    return _coconut_tail_call_of((clipBy))(path,  #78 (line in Coconut source)
        (centerX)(  #80 (line in Coconut source)
        hcat([(lineColor)(c, (fillColor)(c, rect(w, h))) for c in digits])))  #79 (line in Coconut source)


#: defaultColors :: [Colour Double]
#: -- one for each digit
if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorBars)  #63 (line in Coconut source)


defaultColors: T.List[Colour] = [  #87 (line in Coconut source)
    blend(0.1, white, c)  #88 (line in Coconut source)
    for c in (black, red, orange, yellow, green, blue, gray, purple, white, brown)]  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def factorDiagram_(ps: _coconut.typing.Iterable[int]) -> QDiagram:  #93 (line in Coconut source)
    """
    factorDiagram' :: [Integer] -> QDiagram b V2 n Any
    -- for factors in some order, where the first is how many groups there are
    --  on the outside
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(centerXY)(  #99 (line in Coconut source)
        reduce(  #100 (line in Coconut source)
            lambda d, p: primeLayout(defaultColors, p, d),  #101 (line in Coconut source)
            reversed(list(ps)),  #102 (line in Coconut source)
            (lineWidth)(none, (fillColor)(black, circle(1)))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factorDiagram_)  #93 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def factorDiagram(n: int) -> QDiagram:  #108 (line in Coconut source)
    """
    factorDiagram :: Integer -> QDiagram b V2 n Any
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(factorDiagram_)(factors(n))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factorDiagram)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def factors(n: int) -> T.List[int]:  #115 (line in Coconut source)
    """
    factors :: Integer -> [Integer]
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(_factors)(n, 2, [])  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(factors)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _factors(n: int, p: int, found: T.List[int]) -> T.List[int]:  #122 (line in Coconut source)
    while True:  #122 (line in Coconut source)
        if n == 1:  #123 (line in Coconut source)
            return found  #124 (line in Coconut source)
        if p * p > n:  #125 (line in Coconut source)
            return [*found, n]  #126 (line in Coconut source)
        if n % p:  #128 (line in Coconut source)
            try:  #128 (line in Coconut source)
                _coconut_tre_check_0 = _factors is _coconut_recursive_func_0  #128 (line in Coconut source)
            except _coconut.NameError:  #128 (line in Coconut source)
                _coconut_tre_check_0 = False  #128 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #128 (line in Coconut source)
                (n, p, found,) = (n, p + 1, found,)  #128 (line in Coconut source)
                continue  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                return _coconut_tail_call_of(_factors)(n, p + 1, found)  #128 (line in Coconut source)
        try:  #128 (line in Coconut source)
            _coconut_tre_check_0 = _factors is _coconut_recursive_func_0  #128 (line in Coconut source)
        except _coconut.NameError:  #128 (line in Coconut source)
            _coconut_tre_check_0 = False  #128 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #128 (line in Coconut source)
            (n, p, found,) = (n // p, p, [*found, p],)  #128 (line in Coconut source)
            continue  #128 (line in Coconut source)
        else:  #128 (line in Coconut source)
            return _coconut_tail_call_of(_factors)(n // p, p, [*found, p])  #128 (line in Coconut source)
        return None  #122 (line in Coconut source)


_coconut_recursive_func_0 = _factors  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_factors)  #122 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def ensquare(n: float, d: QDiagram) -> QDiagram:  #132 (line in Coconut source)
    """
    ensquare :: n -> QDiagram b V2 n Any -> QDiagram b V2 n Any
    -- puts a diagram into a square with side n
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(atop)(sized(dims2D(0.8 * n, 0.8 * n), centerXY(d)), square(n))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensquare)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def fdGrid(rows: _coconut.typing.Iterable[_coconut.typing.Iterable[int]]) -> QDiagram:  #140 (line in Coconut source)
    """
    fdGrid :: [[Integer]] -> QDiagram b V2 n Any
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(vcat)([hcat([ensquare(1, factorDiagram(n)) for n in row]) for row in rows])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdGrid)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def fdGridList(n: int) -> QDiagram:  #147 (line in Coconut source)
    """
    fdGridList :: Integer -> QDiagram b V2 n Any
    -- the numbers from 1 to the square of n
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(fdGrid)(groupsof(n, range(1, n * n + 1)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdGridList)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def fdMultTable(n: int) -> QDiagram:  #155 (line in Coconut source)
    """
    fdMultTable :: Integer -> QDiagram b V2 n Any
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(fdGrid)([[r * c for c in range(1, n + 1)] for r in range(1, n + 1)])  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdMultTable)  #155 (line in Coconut source)


__all__ = [  #162 (line in Coconut source)
    "colorBars",  #163 (line in Coconut source)
    "defaultColors",  #164 (line in Coconut source)
    "ensquare",  #165 (line in Coconut source)
    "factorDiagram",  #166 (line in Coconut source)
    "factorDiagram_",  #167 (line in Coconut source)
    "factors",  #168 (line in Coconut source)
    "fdGrid",  #169 (line in Coconut source)
    "fdGridList",  #170 (line in Coconut source)
    "fdMultTable",  #171 (line in Coconut source)
    "primeLayout"]  #172 (line in Coconut source)
