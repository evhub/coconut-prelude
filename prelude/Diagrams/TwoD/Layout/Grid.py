#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x843d9496

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Layout/Grid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Layout.Grid (the diagrams-contrib package): diagrams in rows and
columns, where every one gets as much room as the largest.

    gridCat([circle(n) for n in range(1, 10)])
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.classes import mempty  #10 (line in Coconut source)
from prelude.Diagrams.BoundingBox import centerPoint  #11 (line in Coconut source)
from prelude.Diagrams.Combinators import phantom  #12 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginTo  #13 (line in Coconut source)
from prelude.Diagrams.Core.Types import atop  #14 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #14 (line in Coconut source)
from prelude.Diagrams.TwoD.Combinators import hcat  #15 (line in Coconut source)
from prelude.Diagrams.TwoD.Combinators import vcat  #15 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import rect  #16 (line in Coconut source)
from prelude.Diagrams.TwoD.Shapes import square  #16 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import height  #17 (line in Coconut source)
from prelude.Diagrams.TwoD.Size import width  #17 (line in Coconut source)
from prelude.Linear.Affine import P  #18 (line in Coconut source)
from prelude.Linear.Affine import Point  #18 (line in Coconut source)
from prelude.Linear.V2 import V2  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def gridCat(ds: _coconut.typing.Iterable[QDiagram]) -> QDiagram:  #22 (line in Coconut source)
    """
    gridCat :: [QDiagram b V2 n Any] -> QDiagram b V2 n Any
    -- in a grid that's as close to a square as it can be
    """  #26 (line in Coconut source)
    there = list(ds)  #27 (line in Coconut source)
    if there:  #28 (line in Coconut source)
        return _coconut_tail_call_of(gridCat_)(round(len(there)**0.5), there)  #28 (line in Coconut source)
    return _empty  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridCat)  #22 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def gridCat_(columns: int, ds: _coconut.typing.Iterable[QDiagram]) -> QDiagram:  #31 (line in Coconut source)
    """
    gridCat' :: Int -> [QDiagram b V2 n Any] -> QDiagram b V2 n Any
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(_grid)(columns, ds, ident)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridCat_)  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def gridSnake(ds: _coconut.typing.Iterable[QDiagram]) -> QDiagram:  #38 (line in Coconut source)
    """
    gridSnake :: [QDiagram b V2 n Any] -> QDiagram b V2 n Any
    -- where every other row goes from right to left
    """  #42 (line in Coconut source)
    there = list(ds)  #43 (line in Coconut source)
    if there:  #44 (line in Coconut source)
        return _coconut_tail_call_of(gridSnake_)(round(len(there)**0.5), there)  #44 (line in Coconut source)
    return _empty  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridSnake)  #38 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def gridSnake_(columns: int, ds: _coconut.typing.Iterable[QDiagram]) -> QDiagram:  #47 (line in Coconut source)
    """
    gridSnake' :: Int -> [QDiagram b V2 n Any] -> QDiagram b V2 n Any
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(_grid)(columns, ds, lambda rows: [  #51 (line in Coconut source)
        row[::-1] if i % 2 else row for i, row in enumerate(rows)])  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridSnake_)  #47 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _grid(  #56 (line in Coconut source)
    columns: int,  #57 (line in Coconut source)
    ds: _coconut.typing.Iterable[QDiagram],  #58 (line in Coconut source)
    arranged: _coconut.typing.Callable[[T.List[_coconut.typing.Sequence[QDiagram]]], T.List[_coconut.typing.Sequence[QDiagram]]]  #59 (line in Coconut source)
    ) -> QDiagram:  #60 (line in Coconut source)
    there = list(ds)  #61 (line in Coconut source)
    padded = there + [_empty,] * (-len(there) % columns)  #62 (line in Coconut source)
    return _coconut_tail_call_of(vcat)(map(hcat, arranged(list(groupsof(columns, sameBoundingRect(padded))))))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grid)  #56 (line in Coconut source)


_empty: QDiagram = (asTypeOf)(mempty, phantom(square(1)))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def gridWith(func: _coconut.typing.Callable[[int, int], QDiagram], size: (_coconut.typing.Tuple[int, int])) -> QDiagram:  #69 (line in Coconut source)
    """
    gridWith :: (Int -> Int -> QDiagram b V2 n Any) -> (Int, Int) -> QDiagram b V2 n Any
    -- from a function of the column and the row, and how many there are of both
    """  #73 (line in Coconut source)
    columns, rows = size  #74 (line in Coconut source)
    return _coconut_tail_call_of(gridCat_)(columns, [func(x, y) for y in range(rows) for x in range(columns)])  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridWith)  #69 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def sameBoundingSquare(ds: _coconut.typing.Iterable[QDiagram]) -> T.List[QDiagram]:  #78 (line in Coconut source)
    """
    sameBoundingSquare :: [QDiagram b V2 n Any] -> [QDiagram b V2 n Any]
    -- each in the middle of a square that's large enough for all of them
    """  #82 (line in Coconut source)
    there = list(ds)  #83 (line in Coconut source)
    if not there:  #84 (line in Coconut source)
        return []  #85 (line in Coconut source)
    biggest = max(there, key=_side)  #86 (line in Coconut source)
    return _coconut_tail_call_of(_framed)(phantom(square(_side(biggest))), centerPoint(biggest), there)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sameBoundingSquare)  #78 (line in Coconut source)


def _side(d: QDiagram) -> float:  #90 (line in Coconut source)
    return max(width(d), height(d))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_side)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def sameBoundingRect(ds: _coconut.typing.Iterable[QDiagram]) -> T.List[QDiagram]:  #93 (line in Coconut source)
    """
    sameBoundingRect :: [QDiagram b V2 n Any] -> [QDiagram b V2 n Any]
    """  #96 (line in Coconut source)
    there = list(ds)  #97 (line in Coconut source)
    if not there:  #98 (line in Coconut source)
        return []  #99 (line in Coconut source)
    widest, tallest = max(there, key=width), max(there, key=height)  #100 (line in Coconut source)
    middle = P(V2(centerPoint(widest).unP.x, centerPoint(tallest).unP.y))  #101 (line in Coconut source)
    return _coconut_tail_call_of(_framed)(phantom(rect(width(widest), height(tallest))), middle, there)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sameBoundingRect)  #93 (line in Coconut source)


def _framed(box: QDiagram, middle: Point, ds: _coconut.typing.Sequence[QDiagram]) -> T.List[QDiagram]:  #105 (line in Coconut source)
    return [atop(box, moveOriginTo(middle, d)) for d in ds]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_framed)  #105 (line in Coconut source)


__all__ = [  #109 (line in Coconut source)
    "gridCat",  #110 (line in Coconut source)
    "gridCat_",  #111 (line in Coconut source)
    "gridSnake",  #112 (line in Coconut source)
    "gridSnake_",  #113 (line in Coconut source)
    "gridWith",  #114 (line in Coconut source)
    "sameBoundingRect",  #115 (line in Coconut source)
    "sameBoundingSquare"]  #116 (line in Coconut source)
