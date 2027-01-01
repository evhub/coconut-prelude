#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23d7d4c8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/Rasterize.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific.Rasterize: which pixels are inside of a shape, and how much
of each of them is.

Each line changes what's to the right of it: a row of pixels that a line goes
down through is inside of the shape from there on, and one that it goes up
through isn't any more. So each pixel that a line goes through has a Cell, which
says how much of the pixel is to the right of the line, and how much of the
height of the row the line goes through, which is what changes for the rest of
the row. Adding those up from the left is exact.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
from itertools import groupby  #14 (line in Coconut source)
from math import ceil  #15 (line in Coconut source)
from operator import itemgetter  #16 (line in Coconut source)

from prelude.Graphics.Rasterific.Outline import Curve  #18 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import curvesOf  #18 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import flattened  #18 (line in Coconut source)
from prelude.Graphics.Rasterific.Outline import subpaths  #18 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillEvenOdd  #19 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillMethod  #19 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import FillWinding  #19 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Primitive  #19 (line in Coconut source)


# A row, a column, how much is covered in that pixel, and in the ones after it
if TYPE_CHECKING:  #28 (line in Coconut source)
    Cell = _coconut.TypeAliasType("Cell", '(_coconut.typing.Tuple[int, int, float, float])')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Cell = _coconut_type_alias('Cell', '(_coconut.typing.Tuple[int, int, float, float])', _coconut.globals())  #28 (line in Coconut source)


# Where some pixels in a row start, how many there are, and how much of them is covered, from 1 to 255
if TYPE_CHECKING:  #31 (line in Coconut source)
    Run = _coconut.TypeAliasType("Run", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Run = _coconut_type_alias('Run', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #31 (line in Coconut source)



class CoverageSpan(_coconut.NamedTuple("CoverageSpan", [("coverageX", 'float'), ("coverageY", 'float'), ("coverageVal", 'float'), ("coverageLength", 'float')])):  #34 (line in Coconut source)
    """
    data CoverageSpan = CoverageSpan {_coverageX, _coverageY, _coverageVal, _coverageLength :: !Float}
    -- some pixels in a row, that are covered as much as each other
    """  #43 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('coverageX', 'coverageY', 'coverageVal', 'coverageLength')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        coverageX: float  #34 (line in Coconut source)
        coverageY: float  #34 (line in Coconut source)
        coverageVal: float  #34 (line in Coconut source)
        coverageLength: float  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (coverageX, coverageY, coverageVal, coverageLength,) = _coconut.data_field_getters(4)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('coverageX', 'coverageY', 'coverageVal', 'coverageLength'))  #34 (line in Coconut source)

def rasterize(  #46 (line in Coconut source)
    method: FillMethod,  #47 (line in Coconut source)
    prims: _coconut.typing.Sequence[Primitive],  #48 (line in Coconut source)
    width: int,  #49 (line in Coconut source)
    height: int  #50 (line in Coconut source)
    ) -> T.List[CoverageSpan]:  #51 (line in Coconut source)
    """
    rasterize :: FillMethod -> Container Primitive -> [CoverageSpan]
    -- the parts of an image of some size that are in a shape
    """  #55 (line in Coconut source)
    return [  #56 (line in Coconut source)
        CoverageSpan(x, y, covered / 255, size)  #57 (line in Coconut source)
        for y, runs in coverage(method, curvesOf(prims), width, height)  #58 (line in Coconut source)
        for x, size, covered in runs]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rasterize)  #46 (line in Coconut source)


def coverage(  #63 (line in Coconut source)
    method: FillMethod,  #64 (line in Coconut source)
    curves: _coconut.typing.Iterable[Curve],  #65 (line in Coconut source)
    width: int,  #66 (line in Coconut source)
    height: int  #67 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[int, T.List[Run]])]:  #68 (line in Coconut source)
    """The runs of each row that has some."""  #69 (line in Coconut source)
    cells = [  #70 (line in Coconut source)
        cell  #71 (line in Coconut source)
        for run in subpaths(curves)  #72 (line in Coconut source)
        for points in [  #73 (line in Coconut source)
            [point for curve in run for point in flattened(curve)[:-1]] + [run[-1][-1],],]  #74 (line in Coconut source)
        # (a shape that isn't closed is)
        for before, after in zip(points, [*points[1:], points[0]])  #77 (line in Coconut source)
        if before.imag != after.imag  #78 (line in Coconut source)
        for cell in _cells(before, after, width, height)]  #79 (line in Coconut source)
    rows = (  #81 (line in Coconut source)
        (y, _runs(_level(method), width, row))  #82 (line in Coconut source)
        for y, row in groupby(sorted(cells), itemgetter(0)))  #83 (line in Coconut source)
    return [(y, runs) for y, runs in rows if runs]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coverage)  #63 (line in Coconut source)


def _cells(before: complex, after: complex, width: int, height: int) -> _coconut.typing.Iterable[Cell]:  #88 (line in Coconut source)
    """The cells of a line."""  #89 (line in Coconut source)
    is_down = after.imag > before.imag  #90 (line in Coconut source)
    top, bottom = (before, after) if is_down else (after, before)  #91 (line in Coconut source)
    low, high = max(top.imag, 0.0), min(bottom.imag, float(height))  #92 (line in Coconut source)
    if low >= high:  #93 (line in Coconut source)
        return ()  #94 (line in Coconut source)
    slope = (bottom.real - top.real) / (bottom.imag - top.imag)  #95 (line in Coconut source)
    start = top.real - top.imag * slope  #96 (line in Coconut source)
    return (  #97 (line in Coconut source)
        cell  #98 (line in Coconut source)
        for y in range(int(low), ceil(high))  #99 (line in Coconut source)
        for upper, lower in [(max(y, low), min(y + 1, high)),]  #100 (line in Coconut source)
        for cell in _row(  #101 (line in Coconut source)
            y,  #102 (line in Coconut source)
            start + upper * slope,  #103 (line in Coconut source)
            start + lower * slope,  #104 (line in Coconut source)
            lower - upper if is_down else upper - lower,  #105 (line in Coconut source)
            width))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #88 (line in Coconut source)


def _row(y: int, one: float, other: float, tall: float, width: int) -> _coconut.typing.Sequence[Cell]:  #111 (line in Coconut source)
    """The cells of a line that's in one row, from the x that it's at above to the one below."""  #112 (line in Coconut source)
    left, right = (one, other) if one <= other else (other, one)  #113 (line in Coconut source)
    if right <= 0:  #114 (line in Coconut source)
        return ((y, 0, tall, tall),)  #115 (line in Coconut source)
    elif left >= width:  #116 (line in Coconut source)
        return ()  #117 (line in Coconut source)
    column = int(left)  #118 (line in Coconut source)
    if left >= 0 and right <= column + 1:  #119 (line in Coconut source)
        return ((y, column, tall * (column + 1 - (left + right) / 2), tall),)  #120 (line in Coconut source)
    # (it's in many columns, each of which has as much of its height as of its width)
    per = tall / (right - left)  #122 (line in Coconut source)
    first, last = max(left, 0.0), min(right, float(width))  #123 (line in Coconut source)
    before = [(y, 0, -left * per, -left * per),] if left < 0 else []  #124 (line in Coconut source)
    return before + [  #125 (line in Coconut source)
        (y, x, (stop - start) * per * (x + 1 - (start + stop) / 2), (stop - start) * per)  #126 (line in Coconut source)
        for x in range(int(first), ceil(last))  #127 (line in Coconut source)
        for start, stop in [(max(x, first), min(x + 1, last)),]]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #111 (line in Coconut source)


def _runs(level: _coconut.typing.Callable[[float], int], width: int, row: _coconut.typing.Iterable[Cell]) -> T.List[Run]:  #132 (line in Coconut source)
    """The runs of a row, from its cells, which are in order."""  #133 (line in Coconut source)
    pixels = [  #134 (line in Coconut source)
        (x, sum((cell[2] for cell in same)), sum((cell[3] for cell in same)))  #135 (line in Coconut source)
        for x, cells in groupby(row, itemgetter(1))  #136 (line in Coconut source)
        for same in [list(cells),]]  #137 (line in Coconut source)
    befores = scan((_coconut.operator.add), map(_coconut.operator.itemgetter((2)), pixels), 0.0)  #139 (line in Coconut source)
    ends = [*(x for x, _, _ in pixels[1:]), width]  #140 (line in Coconut source)
    return [  #141 (line in Coconut source)
        run  #142 (line in Coconut source)
        for (x, inside, change), before, end in zip(pixels, befores, ends)  #143 (line in Coconut source)
        for run in (  #144 (line in Coconut source)
            (x, 1, level(before + inside)), (x + 1, end - x - 1, level(before + change)))  #145 (line in Coconut source)
        if run[1] and run[2]]  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #132 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    def _level(method: FillMethod) -> _coconut.typing.Callable[[float], int]:  #151 (line in Coconut source)
        """How much of a pixel is covered, from 0 to 255, by how many times it's gone around."""  #151 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #151 (line in Coconut source)
            if _coconut.isinstance(method, _coconut.unhandled_data_type(FillWinding, 0)[0] or FillWinding) or _coconut.isinstance(method, _coconut.unhandled_data_type(FillEvenOdd, 0)[0] or FillEvenOdd):  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(method)  #151 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, FillWinding, 'FillWinding', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FillEvenOdd, 'FillEvenOdd', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(FillWinding, _coconut.typing.cast(FillWinding, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_0):  #154 (line in Coconut source)
            return lambda times: int(min(1.0, abs(times)) * 255 + 0.5)  #154 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(FillEvenOdd, _coconut.typing.cast(FillEvenOdd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #155 (line in Coconut source)
        if _coconut.is_instance(method, _coconut_case_instance_1):  #155 (line in Coconut source)
            return lambda times: int((1 - abs(abs(times) % 2 - 1)) * 255 + 0.5)  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_match_params('1 method', {"method": 'FillMethod', "return": '_coconut.typing.Callable[[float], int]'})  #151 (line in Coconut source)
    def _level(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """How much of a pixel is covered, from 0 to 255, by how many times it's gone around."""  #151 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FillWinding if TYPE_CHECKING or _coconut_type(FillWinding) is _coconut_type else _coconut_checkable(FillWinding)):  #154 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, FillWinding, 'FillWinding', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, FillWinding, 'FillWinding', 0, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)

                return lambda times: int(min(1.0, abs(times)) * 255 + 0.5)  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FillEvenOdd if TYPE_CHECKING or _coconut_type(FillEvenOdd) is _coconut_type else _coconut_checkable(FillEvenOdd)):  #155 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, FillEvenOdd, 'FillEvenOdd', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #155 (line in Coconut source)
                        _coconut_match_check_0 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, FillEvenOdd, 'FillEvenOdd', 0, ())  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)

                return lambda times: int((1 - abs(abs(times) % 2 - 1)) * 255 + 0.5)  #155 (line in Coconut source)



        if not _coconut_match_check_0:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #151 (line in Coconut source)




__all__ = ["Cell", "Run", "CoverageSpan", "rasterize", "coverage"]  #158 (line in Coconut source)
