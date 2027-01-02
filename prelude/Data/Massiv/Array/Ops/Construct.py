#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a839c83

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Massiv/Array/Ops/Construct.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Ops.Construct: making arrays.

Functions whose result could have any representation in Haskell give a delayed array (D) here.
Those whose names end in R take a representation first: makeArrayR(P, Seq(), (3, 4), sum).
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import B  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Comp  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import computeAs  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Dim  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import IndexZeroException  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import insertSz_  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Ix  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import liftIndex  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import liftIndex2  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import manifest  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import pullOutDim_  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import pushed  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Representation  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Seq  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import SomeSize  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Sz  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import throwing  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import toDims  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import toSz  #12 (line in Coconut source)
from prelude.Data.Massiv.Core import Vector  #12 (line in Coconut source)


_range = range  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def empty(dimensions: int=1) -> Array[T.Any, T.Any]:  #42 (line in Coconut source)
    """
    empty :: Load r ix e => Array r ix e
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(Seq(), (0,) * dimensions, lambda: ())  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty)  #42 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def singleton(x: _coconut_typevar_E_0, dimensions: int=1) -> Array[T.Any, _coconut_typevar_E_0]:  #49 (line in Coconut source)
    """
    singleton :: Load r ix e => e -> Array r ix e
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(Seq(), (1,) * dimensions, lambda: (x,))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #49 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def replicate(comp: Comp, sz: SomeSize, x: _coconut_typevar_E_1) -> Array[T.Any, _coconut_typevar_E_1]:  #56 (line in Coconut source)
    """
    replicate :: Load r ix e => Comp -> Sz ix -> e -> Array r ix e
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(comp, sz, const(x))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #56 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def makeArray(comp: Comp, sz: SomeSize, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_E_2]) -> Array[T.Any, _coconut_typevar_E_2]:  #63 (line in Coconut source)
    """
    makeArray :: Load r ix e => Comp -> Sz ix -> (ix -> e) -> Array r ix e
    -- the elements that a function has for each index, an int or a tuple:
    --  makeArray(Seq(), (3, 4), def ((i, j)) => i * j)
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(comp, sz, func)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeArray)  #63 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def makeArrayR(  #72 (line in Coconut source)
    rep: Representation,  #73 (line in Coconut source)
    comp: Comp,  #74 (line in Coconut source)
    sz: SomeSize,  #75 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], _coconut_typevar_E_3]  #76 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_3]:  #77 (line in Coconut source)
    """
    makeArrayR :: Load r ix e => r -> Comp -> Sz ix -> (ix -> e) -> Array r ix e
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_as)(rep, makeArray(comp, sz, func))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeArrayR)  #72 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _as(rep: Representation, arr: Array[T.Any, T.Any]) -> Array[T.Any, T.Any]:  #84 (line in Coconut source)
    if rep.isManifest:  #85 (line in Coconut source)
        return _coconut_tail_call_of(computeAs)(rep, arr)  #85 (line in Coconut source)
    return arr  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as)  #84 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def makeArrayLinear(comp: Comp, sz: SomeSize, func: _coconut.typing.Callable[[int], _coconut_typevar_E_4]) -> Array[T.Any, _coconut_typevar_E_4]:  #88 (line in Coconut source)
    """
    makeArrayLinear :: Load r ix e => Comp -> Sz ix -> (Int -> e) -> Array r ix e
    -- the elements that a function has for their number, in order
    """  #92 (line in Coconut source)
    _coconut_where_size_0 = toSz(sz)  #94 (line in Coconut source)
    _coconut_where_flat_0 = pulled(comp, _coconut_where_size_0.totalElem, func)  #95 (line in Coconut source)


    if _coconut_where_size_0.dimensions == 1:  #93 (line in Coconut source)
        return _coconut_where_flat_0  #93 (line in Coconut source)
    return _coconut_tail_call_of(resized)(_coconut_where_size_0, _coconut_where_flat_0)  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeArrayLinear)  #88 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def resized(sz: Sz, arr: Array[T.Any, T.Any]) -> Array[T.Any, T.Any]:  #98 (line in Coconut source)
    """The same elements in the same order, for another size, which has to have as many."""  #99 (line in Coconut source)
    from prelude.Data.Massiv.Core import fromLinearIndex as _coconut_where_fromLinearIndex_0  #100 (line in Coconut source)
    from prelude.Data.Massiv.Core import toLinearIndex as _coconut_where_toLinearIndex_0  #110 (line in Coconut source)
    _coconut_where_fromLinear_0 = _coconut_partial(_coconut_where_fromLinearIndex_0, arr.size)  #111 (line in Coconut source)
    _coconut_where_linear_0 = _coconut_partial(_coconut_where_toLinearIndex_0, sz)  #112 (line in Coconut source)


    return _coconut_tail_call_of(Array)(  #100 (line in Coconut source)
        arr.representation,  #101 (line in Coconut source)
        arr.comp,  #102 (line in Coconut source)
        sz,  #103 (line in Coconut source)
        # (finding a row is only worth it if the elements aren't all there anyway)
        T.cast(T.Any, arr)._at  #105 (line in Coconut source)
        and (lambda ix: arr.at(_coconut_where_fromLinear_0(_coconut_where_linear_0(ix)))),  #106 (line in Coconut source)
        arr.elements,  #107 (line in Coconut source)
        arr.values if arr.isManifest else None)  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resized)  #98 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def makeArrayLinearR(  #115 (line in Coconut source)
    rep: Representation,  #116 (line in Coconut source)
    comp: Comp,  #117 (line in Coconut source)
    sz: SomeSize,  #118 (line in Coconut source)
    func: _coconut.typing.Callable[[int], _coconut_typevar_E_5]  #119 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_5]:  #120 (line in Coconut source)
    """
    makeArrayLinearR :: Load r ix e => r -> Comp -> Sz ix -> (Int -> e) -> Array r ix e
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_as)(rep, makeArrayLinear(comp, sz, func))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeArrayLinearR)  #115 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def makeVectorR(  #127 (line in Coconut source)
    rep: Representation,  #128 (line in Coconut source)
    comp: Comp,  #129 (line in Coconut source)
    n: int,  #130 (line in Coconut source)
    func: _coconut.typing.Callable[[int], _coconut_typevar_E_6]  #131 (line in Coconut source)
    ) -> Vector[_coconut_typevar_E_6]:  #132 (line in Coconut source)
    """
    makeVectorR :: Load r Ix1 e => r -> Comp -> Sz1 -> (Ix1 -> e) -> Vector r e
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(makeArrayR)(rep, comp, n, func)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeVectorR)  #127 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def iterateN(sz: SomeSize, func: _coconut.typing.Callable[[_coconut_typevar_E_7], _coconut_typevar_E_7], x: _coconut_typevar_E_7) -> Array[T.Any, _coconut_typevar_E_7]:  #139 (line in Coconut source)
    """
    iterateN :: Index ix => Sz ix -> (e -> e) -> e -> Array DL ix e
    -- func(x), func(func(x)), and so on
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(iiterateN)(sz, lambda y, _: func(y), x)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #139 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def iiterateN(sz: SomeSize, func: _coconut.typing.Callable[[_coconut_typevar_E_8, T.Any], _coconut_typevar_E_8], x: _coconut_typevar_E_8) -> Array[T.Any, _coconut_typevar_E_8]:  #147 (line in Coconut source)
    """
    iiterateN :: Index ix => Sz ix -> (e -> ix -> e) -> e -> Array DL ix e
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(Seq(), sz, lambda: _coconut_iter_getitem(scan(func, indices(sz), x), _coconut.slice(1, None)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iiterateN)  #147 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #154 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def unfoldrS_(sz: SomeSize, func: _coconut.typing.Callable[[_coconut_typevar_A_0], (_coconut.typing.Tuple[_coconut_typevar_E_9, _coconut_typevar_A_0])], acc: _coconut_typevar_A_0) -> Array[T.Any, _coconut_typevar_E_9]:  #154 (line in Coconut source)
    """
    unfoldrS_ :: Index ix => Sz ix -> (a -> (e, a)) -> a -> Array DL ix e
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(iunfoldrS_)(sz, lambda x, _: func(x), acc)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrS_)  #154 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def iunfoldrS_(  #161 (line in Coconut source)
    sz: SomeSize,  #162 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_1, T.Any], (_coconut.typing.Tuple[_coconut_typevar_E_10, _coconut_typevar_A_1])],  #163 (line in Coconut source)
    acc:  #164 (line in Coconut source)
    _coconut_typevar_A_1) -> Array[T.Any, _coconut_typevar_E_10]:  #165 (line in Coconut source)
    """
    iunfoldrS_ :: Index ix => Sz ix -> (a -> ix -> (e, a)) -> a -> Array DL ix e
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(Seq(), sz, lambda: _unfolded(func, indices(sz), acc))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iunfoldrS_)  #161 (line in Coconut source)


def _unfolded(  #172 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #173 (line in Coconut source)
    ixs: _coconut.typing.Iterable[T.Any],  #174 (line in Coconut source)
    acc: T.Any) -> _coconut.typing.Iterable[T.Any]:  #175 (line in Coconut source)
    return (  #177 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)),  #179 (line in Coconut source)
        _coconut_iter_getitem(scan((lambda found, ix: func(found[1], ix)), ixs, T.cast(T.Any, (None, acc))), _coconut.slice(1, None))))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfolded)  #172 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def unfoldlS_(sz: SomeSize, func: _coconut.typing.Callable[[_coconut_typevar_A_2], (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_E_11])], acc: _coconut_typevar_A_2) -> Array[T.Any, _coconut_typevar_E_11]:  #183 (line in Coconut source)
    """
    unfoldlS_ :: Index ix => Sz ix -> (a -> (a, e)) -> a -> Array DL ix e
    -- starts with the last element
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(iunfoldlS_)(sz, lambda _, x: func(x), acc)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldlS_)  #183 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def iunfoldlS_(  #191 (line in Coconut source)
    sz: SomeSize,  #192 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_3], (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_E_12])],  #193 (line in Coconut source)
    acc:  #194 (line in Coconut source)
    _coconut_typevar_A_3) -> Array[T.Any, _coconut_typevar_E_12]:  #195 (line in Coconut source)
    """
    iunfoldlS_ :: Index ix => Sz ix -> (ix -> a -> (a, e)) -> a -> Array DL ix e
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(Seq(), sz, lambda: tuple(_unfolded(  #199 (line in Coconut source)
        lambda x, ix: _swapped(func(ix, x)), tuple(indices(sz))[::-1], acc  #200 (line in Coconut source)
        ))[::-1])  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iunfoldlS_)  #191 (line in Coconut source)


def _swapped(pair: T.Any) -> T.Any:  #204 (line in Coconut source)
    return (pair[1], pair[0])  #204 (line in Coconut source)


# Ranges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swapped)  #204 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def range(comp: Comp, start: Ix, stop: Ix) -> Array[T.Any, T.Any]:  #210 (line in Coconut source)
    """
    range :: Index ix => Comp -> ix -> ix -> Array D ix ix
    -- all indices from one to another, without the last one. Haskell's (..:), if comp is Seq()
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(rangeSize)(comp, start, Sz(*toDims(liftIndex2((_coconut_minus), stop, start))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(range)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def rangeStep_(comp: Comp, start: Ix, step: Ix, stop: Ix) -> Array[T.Any, T.Any]:  #218 (line in Coconut source)
    """
    rangeStep' :: Index ix => Comp -> ix -> ix -> ix -> Array D ix ix
    """  #221 (line in Coconut source)
    if 0 in toDims(step):  #222 (line in Coconut source)
        raise IndexZeroException(step)  #223 (line in Coconut source)
    _coconut_where_sizes_0 = liftIndex2(  #225 (line in Coconut source)
        (lambda n, k: -(-n // k)), liftIndex2((_coconut_minus), stop, start), step)  #226 (line in Coconut source)


    return _coconut_tail_call_of(rangeStepSize)(comp, start, step, Sz(*toDims(_coconut_where_sizes_0)))  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeStep_)  #218 (line in Coconut source)


rangeStepM = throwing(rangeStep_)  #230 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def rangeInclusive(comp: Comp, start: Ix, stop: Ix) -> Array[T.Any, T.Any]:  #233 (line in Coconut source)
    """
    rangeInclusive :: Index ix => Comp -> ix -> ix -> Array D ix ix
    -- with the last one. Haskell's (...), if comp is Seq()
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(range)(comp, start, liftIndex((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), stop))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeInclusive)  #233 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def rangeStepInclusive_(  #241 (line in Coconut source)
    comp: Comp,  #242 (line in Coconut source)
    start: Ix,  #243 (line in Coconut source)
    step: Ix,  #244 (line in Coconut source)
    stop: Ix  #245 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #246 (line in Coconut source)
    """
    rangeStepInclusive' :: Index ix => Comp -> ix -> ix -> ix -> Array D ix ix
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(rangeStep_)(comp, start, step, liftIndex((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), stop))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeStepInclusive_)  #241 (line in Coconut source)


rangeStepInclusiveM = throwing(rangeStepInclusive_)  #253 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def rangeSize(comp: Comp, start: Ix, sz: SomeSize) -> Array[T.Any, T.Any]:  #256 (line in Coconut source)
    """
    rangeSize :: Index ix => Comp -> ix -> Sz ix -> Array D ix ix
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(makeArray)(comp, sz, _coconut_partial(liftIndex2, (_coconut.operator.add), start))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeSize)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def rangeStepSize(comp: Comp, start: Ix, step: Ix, sz: SomeSize) -> Array[T.Any, T.Any]:  #263 (line in Coconut source)
    """
    rangeStepSize :: Index ix => Comp -> ix -> ix -> Sz ix -> Array D ix ix
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(makeArray)(comp, sz, lambda ix: liftIndex2((_coconut.operator.add), start, liftIndex2((_coconut.operator.mul), ix, step)))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rangeStepSize)  #263 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def enumFromN(comp: Comp, start: T.Any, n: int) -> Vector[T.Any]:  #270 (line in Coconut source)
    """
    enumFromN :: Num e => Comp -> e -> Sz1 -> Vector D e
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(makeArray)(comp, n, (_coconut_left_section(_coconut.operator.add, start)))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromN)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def enumFromStepN(comp: Comp, start: T.Any, step: T.Any, n: int) -> Vector[T.Any]:  #277 (line in Coconut source)
    """
    enumFromStepN :: Num e => Comp -> e -> e -> Sz1 -> Vector D e
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(makeArray)(comp, n, lambda i: start + i * step)  #281 (line in Coconut source)


# From smaller arrays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromStepN)  #277 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def expandWithin_(  #287 (line in Coconut source)
    dim: Dim,  #288 (line in Coconut source)
    n: int,  #289 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_4, int], _coconut_typevar_E_13],  #290 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_A_4]  #291 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_13]:  #292 (line in Coconut source)
    """
    expandWithin' :: (Index ix, Manifest r a) => Dim -> Sz1 -> (a -> Ix1 -> b) -> Array r (Lower ix) a -> Array D ix b
    -- a new dimension, along which each element becomes n others
    """  #296 (line in Coconut source)
    _coconut_where_expanded_0 = lambda i, ix: func(arr.at(ix), i)  #300 (line in Coconut source)


    return _coconut_tail_call_of(makeArray)(  #297 (line in Coconut source)
        arr.comp, insertSz_(arr.size, dim, n), lambda ix: _coconut_where_expanded_0(*pullOutDim_(ix, dim)))  #298 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandWithin_)  #287 (line in Coconut source)


expandWithin = expandWithin_  #303 (line in Coconut source)
expandWithinM = throwing(expandWithin_)  #304 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #307 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def expandOuter(  #307 (line in Coconut source)
    n: int,  #308 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_5, int], _coconut_typevar_E_14],  #309 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_A_5]  #310 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_14]:  #311 (line in Coconut source)
    """
    expandOuter :: (Index ix, Manifest r a) => Sz1 -> (a -> Ix1 -> b) -> Array r (Lower ix) a -> Array D ix b
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(expandWithin_)(arr.size.dimensions + 1, n, func, arr)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandOuter)  #307 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def expandInner(  #318 (line in Coconut source)
    n: int,  #319 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_6, int], _coconut_typevar_E_15],  #320 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_A_6]  #321 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_15]:  #322 (line in Coconut source)
    """
    expandInner :: (Index ix, Manifest r a) => Sz1 -> (a -> Ix1 -> b) -> Array r (Lower ix) a -> Array D ix b
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(expandWithin_)(1, n, func, arr)  #326 (line in Coconut source)


# From actions and generators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandInner)  #318 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def makeArrayA(sz: SomeSize, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #332 (line in Coconut source)
    """
    makeArrayA :: (Manifest r e, Index ix, Applicative f) => Sz ix -> (ix -> f e) -> f (Array r ix e)
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(makeArrayAR)(B, sz, func)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeArrayA)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def makeArrayAR(rep: Representation, sz: SomeSize, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #339 (line in Coconut source)
    """
    makeArrayAR :: (Manifest r e, Index ix, Applicative f) => r -> Sz ix -> (ix -> f e) -> f (Array r ix e)
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(manifest, rep, Seq(), sz), traverse(func, list(indices(sz))))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeArrayAR)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def makeArrayLinearA(sz: SomeSize, func: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #346 (line in Coconut source)
    """
    makeArrayLinearA :: (Manifest r e, Index ix, Applicative f) => Sz ix -> (Int -> f e) -> f (Array r ix e)
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(manifest, B, Seq(), sz), traverse(func, list(_range(toSz(sz).totalElem))))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeArrayLinearA)  #346 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #353 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #353 (line in Coconut source)

def randomArrayS(gen: _coconut_typevar_G_0, sz: SomeSize, func: _coconut.typing.Callable[[_coconut_typevar_G_0], (_coconut.typing.Tuple[_coconut_typevar_E_16, _coconut_typevar_G_0])]) -> (_coconut.typing.Tuple[_coconut_typevar_G_0, Array[T.Any, _coconut_typevar_E_16]]):  #353 (line in Coconut source)
    """
    randomArrayS :: (Manifest r e, Index ix) => g -> Sz ix -> (g -> (e, g)) -> (g, Array r ix e)
    -- an array of random numbers, and the generator for others:
    --  randomArrayS(mkStdGen(1), (2, 3), random$(float))
    """  #358 (line in Coconut source)
    _coconut_where_found_0: T.List[T.Any] = list(  #360 (line in Coconut source)
        scan((lambda last, _: func(last[1])), indices(sz), T.cast(T.Any, (None, gen))))  #361 (line in Coconut source)


    return (_coconut_where_found_0[-1][1], manifest(B, Seq(), sz, [x for x, _ in _coconut_where_found_0[1:]]))  #359 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomArrayS)  #353 (line in Coconut source)


_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #365 (line in Coconut source)
_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #365 (line in Coconut source)

@_coconut_tco  #375 (line in Coconut source)
def randomArray(  #365 (line in Coconut source)
    gen: _coconut_typevar_G_1,  #366 (line in Coconut source)
    split: _coconut.typing.Callable[[_coconut_typevar_G_1], (_coconut.typing.Tuple[_coconut_typevar_G_1, _coconut_typevar_G_1])],  #367 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_G_1], (_coconut.typing.Tuple[_coconut_typevar_E_17, _coconut_typevar_G_1])],  #368 (line in Coconut source)
    comp: Comp,  #369 (line in Coconut source)
    sz: SomeSize  #370 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_E_17]:  #371 (line in Coconut source)
    """
    randomArray :: Index ix => g -> (g -> (g, g)) -> (g -> (e, g)) -> Comp -> Sz ix -> Array DL ix e
    -- the same numbers each time that it's computed
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(comp, sz, lambda: _seeded(gen, split, func, comp, toSz(sz).totalElem))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(randomArray)  #365 (line in Coconut source)


def _seeded(gen: T.Any, split: T.Any, func: T.Any, comp: Comp, total: int) -> _coconut.typing.Iterable[T.Any]:  #379 (line in Coconut source)
    """Each thread's part of the elements has a generator of its own, as in Haskell."""  #380 (line in Coconut source)
    from prelude.Data.Massiv.Core import numWorkers as _coconut_where_numWorkers_0  #384 (line in Coconut source)
    _coconut_where_workers_0 = _coconut_where_numWorkers_0(comp)  #385 (line in Coconut source)
    _coconut_where_each_0, _coconut_where_rest_0 = divmod(total, _coconut_where_workers_0)  #386 (line in Coconut source)
    _coconut_where_sizes_1 = [*([_coconut_where_each_0,] * _coconut_where_workers_0), _coconut_where_rest_0]  #387 (line in Coconut source)
    _coconut_where_gens_0 = [  #388 (line in Coconut source)
        one for one, _ in scan(  #389 (line in Coconut source)
            (lambda found, _: split(found[1])), _range(_coconut_where_workers_0), split(gen))]  #390 (line in Coconut source)


    return flatten([  #381 (line in Coconut source)
        _unfolded(lambda g, _: func(g), _range(n), one) for n, one in zip(_coconut_where_sizes_1, _coconut_where_gens_0)])  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seeded)  #379 (line in Coconut source)


__all__ = [  #395 (line in Coconut source)
    "empty",  #396 (line in Coconut source)
    "enumFromN",  #397 (line in Coconut source)
    "enumFromStepN",  #398 (line in Coconut source)
    "expandInner",  #399 (line in Coconut source)
    "expandOuter",  #400 (line in Coconut source)
    "expandWithin",  #401 (line in Coconut source)
    "expandWithin_",  #402 (line in Coconut source)
    "expandWithinM",  #403 (line in Coconut source)
    "iiterateN",  #404 (line in Coconut source)
    "iterateN",  #405 (line in Coconut source)
    "iunfoldlS_",  #406 (line in Coconut source)
    "iunfoldrS_",  #407 (line in Coconut source)
    "makeArray",  #408 (line in Coconut source)
    "makeArrayA",  #409 (line in Coconut source)
    "makeArrayAR",  #410 (line in Coconut source)
    "makeArrayLinear",  #411 (line in Coconut source)
    "makeArrayLinearA",  #412 (line in Coconut source)
    "makeArrayLinearR",  #413 (line in Coconut source)
    "makeArrayR",  #414 (line in Coconut source)
    "makeVectorR",  #415 (line in Coconut source)
    "randomArray",  #416 (line in Coconut source)
    "randomArrayS",  #417 (line in Coconut source)
    "range",  #418 (line in Coconut source)
    "rangeInclusive",  #419 (line in Coconut source)
    "rangeSize",  #420 (line in Coconut source)
    "rangeStep_",  #421 (line in Coconut source)
    "rangeStepInclusive_",  #422 (line in Coconut source)
    "rangeStepInclusiveM",  #423 (line in Coconut source)
    "rangeStepM",  #424 (line in Coconut source)
    "rangeStepSize",  #425 (line in Coconut source)
    "replicate",  #426 (line in Coconut source)
    "resized",  #427 (line in Coconut source)
    "singleton",  #428 (line in Coconut source)
    "unfoldlS_",  #429 (line in Coconut source)
    "unfoldrS_"]  #430 (line in Coconut source)
