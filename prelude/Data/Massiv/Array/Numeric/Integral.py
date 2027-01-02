#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73bb25bc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Massiv/Array/Numeric/Integral.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Numeric.Integral: definite integrals, for each cell of a grid.

    bell = (scale, x) => exp(-scale(x) ** 2)
    simpsonsRule(Seq(), P, bell, -2.0, 1.0, 4, 128)    # from -2 to -1, -1 to 0, 0 to 1, and 1 to 2

A function gets another one, scale, which turns (one number of) an index into a place. All of them
take where the grid starts, how wide a cell is, how many cells there are, and how many samples
to take for each.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Data.Massiv.Array.Ops.Construct import makeArray  #14 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Transform import extract_  #15 (line in Coconut source)
from prelude.Data.Massiv.Array.Stencil import mapStencil  #16 (line in Coconut source)
from prelude.Data.Massiv.Array.Stencil import Stencil  #16 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import Comp  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import computeAs  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import computeWithStrideAs  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import Dim  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import Fill  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import liftSz  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import Representation  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import setDim_  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import SomeSize  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import toDims  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import toSz  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import zeroIndex  #17 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Array[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Array[T.Any, T.Any]', _coconut.globals())  #34 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    _Function = _coconut.TypeAliasType("_Function", '_coconut.typing.Callable[[_coconut.typing.Callable[[int], T.Any], T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _Function = _coconut_type_alias('_Function', '_coconut.typing.Callable[[_coconut.typing.Callable[[int], T.Any], T.Any], T.Any]', _coconut.globals())  #35 (line in Coconut source)



@_coconut_tco  #38 (line in Coconut source)
def midpointStencil(  #38 (line in Coconut source)
    dx: T.Any,  #39 (line in Coconut source)
    dimensions: int,  #40 (line in Coconut source)
    dim: Dim,  #41 (line in Coconut source)
    n: int  #42 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #43 (line in Coconut source)
    """
    midpointStencil :: (Fractional e, Index ix) => e -> Dim -> Int -> Stencil ix e e
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(_along)(dimensions, dim, n, lambda samples: dx * reduce((_coconut.operator.add), samples))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(midpointStencil)  #38 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def trapezoidStencil(  #50 (line in Coconut source)
    dx: T.Any,  #51 (line in Coconut source)
    dimensions: int,  #52 (line in Coconut source)
    dim: Dim,  #53 (line in Coconut source)
    n: int  #54 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #55 (line in Coconut source)
    """
    trapezoidStencil :: (Fractional e, Index ix) => e -> Dim -> Int -> Stencil ix e e
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(_along)(dimensions, dim, n + 1, lambda samples: dx / 2 * (  #59 (line in Coconut source)
        reduce(lambda x, y: x + 2 * y, samples[1:-1], samples[0]) + samples[-1]))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trapezoidStencil)  #50 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def simpsonsStencil(  #64 (line in Coconut source)
    dx: T.Any,  #65 (line in Coconut source)
    dimensions: int,  #66 (line in Coconut source)
    dim: Dim,  #67 (line in Coconut source)
    n: int  #68 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #69 (line in Coconut source)
    """
    simpsonsStencil :: (Fractional e, Index ix) => e -> Dim -> Int -> Stencil ix e e
    """  #72 (line in Coconut source)
    if n % 2:  #73 (line in Coconut source)
        raise ValueError(  #74 (line in Coconut source)
            f"Number of sample points for Simpson's rule stencil should be even, but received: {n}")  #75 (line in Coconut source)
    return _coconut_tail_call_of(_along)(dimensions, dim, n + 1, lambda samples: dx / 3 * reduce(  #77 (line in Coconut source)
        (lambda acc, i: acc + samples[i] + 4 * samples[i + 1] + samples[i + 2]),  #78 (line in Coconut source)
        range(0, n, 2),  #79 (line in Coconut source)
        0))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpsonsStencil)  #64 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _along(  #84 (line in Coconut source)
    dimensions: int,  #85 (line in Coconut source)
    dim: Dim,  #86 (line in Coconut source)
    size: int,  #87 (line in Coconut source)
    func: _coconut.typing.Callable[[T.List[T.Any]], T.Any]  #88 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #89 (line in Coconut source)
    """A stencil of elements that are next to each other along one dimension."""  #90 (line in Coconut source)
    _coconut_where_start_0 = zeroIndex(dimensions)  #94 (line in Coconut source)
    _coconut_where_places_0 = [setDim_(_coconut_where_start_0, dim, i) for i in range(size)]  #95 (line in Coconut source)


    return _coconut_tail_call_of(Stencil)(toSz(setDim_((1,) * dimensions if dimensions > 1 else 1, dim, size)), _coconut_where_start_0, lambda get: (  #91 (line in Coconut source)
        func([get(ix) for ix in _coconut_where_places_0])))  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #84 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def integrateWith(  #98 (line in Coconut source)
    stencil: _coconut.typing.Callable[[Dim, int], Stencil[T.Any, T.Any]],  #99 (line in Coconut source)
    dim: Dim,  #100 (line in Coconut source)
    n: int,  #101 (line in Coconut source)
    arr: _Any  #102 (line in Coconut source)
    ) -> _Any:  #103 (line in Coconut source)
    """
    integrateWith :: (Fractional e, StrideLoad DW ix e, Manifest r e) => (Dim -> Int -> Stencil ix e e) -> Dim -> Int -> Array r ix e -> Array r ix e
    """  #106 (line in Coconut source)
    _coconut_where_steps_0 = setDim_(  #110 (line in Coconut source)
        (1,) * arr.size.dimensions if arr.size.dimensions > 1 else 1, dim, n)  #111 (line in Coconut source)


    return _coconut_tail_call_of(computeWithStrideAs)(  #107 (line in Coconut source)
        arr.representation, toDims(_coconut_where_steps_0), mapStencil(Fill(0), stencil(dim, n), arr))  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(integrateWith)  #98 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def integralApprox(  #115 (line in Coconut source)
    stencil: _coconut.typing.Callable[[T.Any, int, Dim, int], Stencil[T.Any, T.Any]],  #116 (line in Coconut source)
    width: T.Any,  #117 (line in Coconut source)
    sz: SomeSize,  #118 (line in Coconut source)
    n: int,  #119 (line in Coconut source)
    arr: _Any  #120 (line in Coconut source)
    ) -> _Any:  #121 (line in Coconut source)
    """
    integralApprox :: (Fractional e, StrideLoad DW ix e, Manifest r e) => (e -> Dim -> Int -> Stencil ix e e) -> e -> Sz ix -> Int -> Array r ix e -> Array D ix e
    """  #124 (line in Coconut source)
    _coconut_where_dimensions_0 = toSz(sz).dimensions  #130 (line in Coconut source)


    return _coconut_tail_call_of(extract_)(zeroIndex(_coconut_where_dimensions_0), sz, reduce(  #125 (line in Coconut source)
        (lambda found, dim: integrateWith(_coconut_partial(stencil, width / n, _coconut_where_dimensions_0), dim, n, found)),  #126 (line in Coconut source)
        range(1, _coconut_where_dimensions_0 + 1),  #127 (line in Coconut source)
        arr))  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(integralApprox)  #115 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def midpointRule(  #133 (line in Coconut source)
    comp: Comp,  #134 (line in Coconut source)
    rep: Representation,  #135 (line in Coconut source)
    func: _Function,  #136 (line in Coconut source)
    start: T.Any,  #137 (line in Coconut source)
    width: T.Any,  #138 (line in Coconut source)
    sz: SomeSize,  #139 (line in Coconut source)
    n: int  #140 (line in Coconut source)
    ) -> _Any:  #141 (line in Coconut source)
    """
    midpointRule :: (Fractional e, StrideLoad DW ix e, Manifest r e) => Comp -> r -> ((Int -> e) -> ix -> e) -> e -> e -> Sz ix -> Int -> Array D ix e
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(integralApprox)(midpointStencil, width, sz, n, computeAs(  #145 (line in Coconut source)
        rep, fromFunctionMidpoint(comp, func, start, width, sz, n)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(midpointRule)  #133 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def trapezoidRule(  #150 (line in Coconut source)
    comp: Comp,  #151 (line in Coconut source)
    rep: Representation,  #152 (line in Coconut source)
    func: _Function,  #153 (line in Coconut source)
    start: T.Any,  #154 (line in Coconut source)
    width: T.Any,  #155 (line in Coconut source)
    sz: SomeSize,  #156 (line in Coconut source)
    n: int  #157 (line in Coconut source)
    ) -> _Any:  #158 (line in Coconut source)
    """
    trapezoidRule :: (Fractional e, StrideLoad DW ix e, Manifest r e) => Comp -> r -> ((Int -> e) -> ix -> e) -> e -> e -> Sz ix -> Int -> Array D ix e
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(integralApprox)(trapezoidStencil, width, sz, n, computeAs(  #162 (line in Coconut source)
        rep, fromFunction(comp, func, start, width, sz, n)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trapezoidRule)  #150 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def simpsonsRule(  #167 (line in Coconut source)
    comp: Comp,  #168 (line in Coconut source)
    rep: Representation,  #169 (line in Coconut source)
    func: _Function,  #170 (line in Coconut source)
    start: T.Any,  #171 (line in Coconut source)
    width: T.Any,  #172 (line in Coconut source)
    sz: SomeSize,  #173 (line in Coconut source)
    n: int  #174 (line in Coconut source)
    ) -> _Any:  #175 (line in Coconut source)
    """
    simpsonsRule :: (Fractional e, StrideLoad DW ix e, Manifest r e) => Comp -> r -> ((Int -> e) -> ix -> e) -> e -> e -> Sz ix -> Int -> Array D ix e
    -- n has to be even
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(integralApprox)(simpsonsStencil, width, sz, n, computeAs(  #180 (line in Coconut source)
        rep, fromFunction(comp, func, start, width, sz, n)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpsonsRule)  #167 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def fromFunction(  #185 (line in Coconut source)
    comp: Comp,  #186 (line in Coconut source)
    func: _Function,  #187 (line in Coconut source)
    start: T.Any,  #188 (line in Coconut source)
    width: T.Any,  #189 (line in Coconut source)
    sz: SomeSize,  #190 (line in Coconut source)
    n: int  #191 (line in Coconut source)
    ) -> _Any:  #192 (line in Coconut source)
    """
    fromFunction :: (Index ix, Fractional a) => Comp -> ((Int -> a) -> ix -> e) -> a -> a -> Sz ix -> Int -> Array D ix e
    -- samples of a function at the edges of each cell's n parts
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(makeArray)(comp, liftSz(lambda k: n * k + 1, sz), _coconut_lambda_partial(func, lambda i: start + width * i / n))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #185 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def fromFunctionMidpoint(  #200 (line in Coconut source)
    comp: Comp,  #201 (line in Coconut source)
    func: _Function,  #202 (line in Coconut source)
    start: T.Any,  #203 (line in Coconut source)
    width: T.Any,  #204 (line in Coconut source)
    sz: SomeSize,  #205 (line in Coconut source)
    n: int  #206 (line in Coconut source)
    ) -> _Any:  #207 (line in Coconut source)
    """
    fromFunctionMidpoint :: (Index ix, Fractional a) => Comp -> ((Int -> a) -> ix -> e) -> a -> a -> Sz ix -> Int -> Array D ix e
    -- samples in the middle of each cell's n parts
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(makeArray)(comp, liftSz((_coconut_left_section(_coconut.operator.mul, n)), sz), _coconut_lambda_partial(func, lambda i: width / n / 2 + start + width * i / n))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunctionMidpoint)  #200 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "fromFunction",  #216 (line in Coconut source)
    "fromFunctionMidpoint",  #217 (line in Coconut source)
    "integralApprox",  #218 (line in Coconut source)
    "integrateWith",  #219 (line in Coconut source)
    "midpointRule",  #220 (line in Coconut source)
    "midpointStencil",  #221 (line in Coconut source)
    "simpsonsRule",  #222 (line in Coconut source)
    "simpsonsStencil",  #223 (line in Coconut source)
    "trapezoidRule",  #224 (line in Coconut source)
    "trapezoidStencil"]  #225 (line in Coconut source)
