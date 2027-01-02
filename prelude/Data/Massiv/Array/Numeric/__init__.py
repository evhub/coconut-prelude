#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a02f82d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Massiv/Array/Numeric/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Numeric: arithmetic with whole arrays.

The operators with ! raise a SizeMismatchException if the sizes differ, and those with dots at
both ends give it to any MonadThrow (Maybe, Either, IO, …). A dot at one end says where the array
is, and the other argument is a number. They have to be imported by name:

    from prelude.Data.Massiv.Array import operator !+!, operator .*, operator !><!
    a !+! (b .* 2)
    a !><! b    # matrix multiplication

Python's own operators work too, element by element: a + b * 2.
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



import math as _math  #15 (line in Coconut source)
import operator as _operator  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base import num as _num  #19 (line in Coconut source)
from prelude.base.foldable import toList  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import makeArray  #21 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import B  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import Comp  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import DL  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import likeIt  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import manifest  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import mapped  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import Matrix  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import P  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import relabeled  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import Seq  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeMismatchException  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import Sz  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import throwing  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import Vector  #22 (line in Coconut source)
from prelude.Data.Massiv.Core import zipped  #22 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Array[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Array[T.Any, T.Any]', _coconut.globals())  #43 (line in Coconut source)



_zippedM = throwing(zipped)  #46 (line in Coconut source)




@_coconut_tco  #70 (line in Coconut source)
def _coconut_op_U21_U2b_U21(a: _Any, b: _Any) -> _Any:  #70 (line in Coconut source)
    """
    (!+!) :: (Index ix, Numeric r e) => Array r ix e -> Array r ix e -> Array r ix e
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(zipped)((_coconut.operator.add), a, b)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2b_U21)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _coconut_op_U2e_U2b_U2e(a: _Any, b: _Any) -> T.Any:  #77 (line in Coconut source)
    """
    (.+.) :: (Index ix, Numeric r e, MonadThrow m) => Array r ix e -> Array r ix e -> m (Array r ix e)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_zippedM)((_coconut.operator.add), a, b)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2b_U2e)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _coconut_op_U2e_U2b(a: _Any, x: T.Any) -> _Any:  #84 (line in Coconut source)
    """
    (.+) :: (Index ix, Numeric r e) => Array r ix e -> e -> Array r ix e
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), a)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2b)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _coconut_op_U2b_U2e(x: T.Any, a: _Any) -> _Any:  #91 (line in Coconut source)
    """
    (+.) :: (Index ix, Numeric r e) => e -> Array r ix e -> Array r ix e
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut.operator.add, x)), a)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U2e)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _coconut_op_U21_U2d_U21(a: _Any, b: _Any) -> _Any:  #98 (line in Coconut source)
    """
    (!-!) :: (Index ix, Numeric r e) => Array r ix e -> Array r ix e -> Array r ix e
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(zipped)((_coconut_minus), a, b)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2d_U21)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _coconut_op_U2e_U2d_U2e(a: _Any, b: _Any) -> T.Any:  #105 (line in Coconut source)
    """
    (.-.) :: (Index ix, Numeric r e, MonadThrow m) => Array r ix e -> Array r ix e -> m (Array r ix e)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(_zippedM)((_coconut_minus), a, b)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d_U2e)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _coconut_op_U2e_U2d(a: _Any, x: T.Any) -> _Any:  #112 (line in Coconut source)
    """
    (.-) :: (Index ix, Numeric r e) => Array r ix e -> e -> Array r ix e
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_complex_partial(_coconut_minus, {1: x}, 2, ())), a)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _coconut_op_U2d_U2e(x: T.Any, a: _Any) -> _Any:  #119 (line in Coconut source)
    """
    (-.) :: (Index ix, Numeric r e) => e -> Array r ix e -> Array r ix e
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut_minus, x)), a)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U2e)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _coconut_op_U21_U2a_U21(a: _Any, b: _Any) -> _Any:  #126 (line in Coconut source)
    """
    (!*!) :: (Index ix, Numeric r e) => Array r ix e -> Array r ix e -> Array r ix e
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(zipped)((_coconut.operator.mul), a, b)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2a_U21)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _coconut_op_U2e_U2a_U2e(a: _Any, b: _Any) -> T.Any:  #133 (line in Coconut source)
    """
    (.*.) :: (Index ix, Numeric r e, MonadThrow m) => Array r ix e -> Array r ix e -> m (Array r ix e)
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_zippedM)((_coconut.operator.mul), a, b)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2a_U2e)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _coconut_op_U2e_U2a(a: _Any, x: T.Any) -> _Any:  #140 (line in Coconut source)
    """
    (.*) :: (Index ix, Numeric r e) => Array r ix e -> e -> Array r ix e
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_complex_partial(_coconut.operator.mul, {1: x}, 2, ())), a)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2a)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _coconut_op_U2a_U2e(x: T.Any, a: _Any) -> _Any:  #147 (line in Coconut source)
    """
    (*.) :: (Index ix, Numeric r e) => e -> Array r ix e -> Array r ix e
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut.operator.mul, x)), a)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U2e)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _coconut_op_U21_U2f_U21(a: _Any, b: _Any) -> _Any:  #154 (line in Coconut source)
    """
    (!/!) :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e -> Array r ix e
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(zipped)((_coconut.operator.truediv), a, b)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2f_U21)  #154 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _coconut_op_U2e_U2f_U2e(a: _Any, b: _Any) -> T.Any:  #161 (line in Coconut source)
    """
    (./.) :: (Index ix, NumericFloat r e, MonadThrow m) => Array r ix e -> Array r ix e -> m (Array r ix e)
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_zippedM)((_coconut.operator.truediv), a, b)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f_U2e)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _coconut_op_U2e_U2f(a: _Any, x: T.Any) -> _Any:  #168 (line in Coconut source)
    """
    (./) :: (Index ix, NumericFloat r e) => Array r ix e -> e -> Array r ix e
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_complex_partial(_coconut.operator.truediv, {1: x}, 2, ())), a)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _coconut_op_U2f_U2e(x: T.Any, a: _Any) -> _Any:  #175 (line in Coconut source)
    """
    (/.) :: (Index ix, NumericFloat r e) => e -> Array r ix e -> Array r ix e
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut.operator.truediv, x)), a)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2e)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _coconut_op_U2e_U5e(a: _Any, n: int) -> _Any:  #182 (line in Coconut source)
    """
    (.^) :: (Index ix, Numeric r e) => Array r ix e -> Int -> Array r ix e
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_complex_partial(_coconut.operator.pow, {1: n}, 2, ())), a)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U5e)  #182 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _coconut_op_U2e_U5e_U5e(a: _Any, n: int) -> _Any:  #189 (line in Coconut source)
    """
    (.^^) :: (Index ix, Numeric r e, Fractional e, Integral b) => Array r ix e -> b -> Array r ix e
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((lambda x: x**n if n >= 0 else 1 / x**-n), a)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U5e_U5e)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _coconut_op_U2e_U2a_U2a(a: _Any, b: _Any) -> _Any:  #196 (line in Coconut source)
    """
    (.**) :: (Source r1 e, Source r2 e, Index ix, Floating e) => Array r1 ix e -> Array r2 ix e -> Array D ix e
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(zipped)((_coconut.operator.pow), a, b)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2a_U2a)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _together(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arrs: T.Any, dimensions: int) -> _Any:  #203 (line in Coconut source)
    """All arrays, element by element, in the representation of the first one."""  #204 (line in Coconut source)
    _coconut_where_found_0: T.List[_Any] = list(toList(arrs))  #210 (line in Coconut source)
    _coconut_where__reduced_0 = lambda xs: likeIt(xs[0], reduce(_coconut_partial(zipped, func), xs))  #211 (line in Coconut source)


    if not _coconut_where_found_0:  #206 (line in Coconut source)
        return _coconut_tail_call_of(manifest)(P, Seq(), (0,) * dimensions, ())  #206 (line in Coconut source)
    if _coconut_where_found_0[0].isManifest:  #207 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where__reduced_0)(_coconut_where_found_0)  #207 (line in Coconut source)
    return reduce(_coconut_partial(zipped, func), _coconut_where_found_0)  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #203 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def sumArrays_(arrs: T.Any, dimensions: int=1) -> _Any:  #214 (line in Coconut source)
    """
    sumArrays' :: (Foldable t, Load r ix e, Numeric r e) => t (Array r ix e) -> Array r ix e
    -- dimensions are those of the empty array that there is if there are no arrays
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_together)((_coconut.operator.add), arrs, dimensions)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumArrays_)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def productArrays_(arrs: T.Any, dimensions: int=1) -> _Any:  #222 (line in Coconut source)
    """
    productArrays' :: (Foldable t, Load r ix e, Numeric r e) => t (Array r ix e) -> Array r ix e
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_together)((_coconut.operator.mul), arrs, dimensions)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productArrays_)  #222 (line in Coconut source)


sumArraysM = throwing(sumArrays_)  #229 (line in Coconut source)
productArraysM = throwing(productArrays_)  #230 (line in Coconut source)


# Vectors and matrices:


def _dot(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #236 (line in Coconut source)
    return reduce((_coconut.operator.add), map((_coconut.operator.mul), xs, ys), 0)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dot)  #236 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def dot_(a: Vector[T.Any], b: Vector[T.Any]) -> T.Any:  #239 (line in Coconut source)
    """What !.! does."""  #240 (line in Coconut source)
    if a.size != b.size:  #241 (line in Coconut source)
        raise SizeMismatchException(a.size, b.size)  #242 (line in Coconut source)
    return _coconut_tail_call_of(_dot)(a.elements(), b.elements())  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dot_)  #239 (line in Coconut source)


dotM = throwing(dot_)  #246 (line in Coconut source)


def _rows(m: Matrix[T.Any]) -> T.List[T.Tuple[T.Any, ...]]:  #249 (line in Coconut source)
    _coconut_where_values_0, _coconut_where_n_0 = m.values, tuple(m.size)[1]  #251 (line in Coconut source)


    return [_coconut_where_values_0[i * _coconut_where_n_0:(i + 1) * _coconut_where_n_0] for i in range(tuple(m.size)[0])]  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #249 (line in Coconut source)


def _columns(m: Matrix[T.Any]) -> T.List[T.Tuple[T.Any, ...]]:  #254 (line in Coconut source)
    _coconut_where_values_1, _coconut_where_n_1 = m.values, tuple(m.size)[1]  #256 (line in Coconut source)


    return [_coconut_where_values_1[j::_coconut_where_n_1] for j in range(_coconut_where_n_1)]  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #254 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def multiplyMatrixByVector_(m: Matrix[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #259 (line in Coconut source)
    """What !>< does."""  #260 (line in Coconut source)
    if tuple(m.size)[1] != len(v):  #261 (line in Coconut source)
        raise SizeMismatchException(m.size, Sz(len(v), 1))  #262 (line in Coconut source)
    return _coconut_tail_call_of(likeIt)(  #263 (line in Coconut source)
        m, manifest(B, m.comp, len(_rows(m)), [_dot(row, v.values) for row in _rows(m)]))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplyMatrixByVector_)  #259 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def multiplyVectorByMatrix_(v: Vector[T.Any], m: Matrix[T.Any]) -> Vector[T.Any]:  #268 (line in Coconut source)
    """What ><! does."""  #269 (line in Coconut source)
    if tuple(m.size)[0] != len(v):  #270 (line in Coconut source)
        raise SizeMismatchException(Sz(1, len(v)), m.size)  #271 (line in Coconut source)
    return _coconut_tail_call_of(likeIt)(  #272 (line in Coconut source)
        m,  #273 (line in Coconut source)
        manifest(  #274 (line in Coconut source)
            B,  #275 (line in Coconut source)
            m.comp,  #276 (line in Coconut source)
            tuple(m.size)[1],  #277 (line in Coconut source)
            [_dot(v.values, column) for column in _columns(m)]))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplyVectorByMatrix_)  #268 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def multiplyMatrices_(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #283 (line in Coconut source)
    """What !><! does."""  #284 (line in Coconut source)
    if tuple(a.size)[1] != tuple(b.size)[0]:  #285 (line in Coconut source)
        raise SizeMismatchException(a.size, b.size)  #286 (line in Coconut source)
    columns = _columns(b)  #287 (line in Coconut source)
    return _coconut_tail_call_of(likeIt)(a, manifest(  #288 (line in Coconut source)
        B,  #289 (line in Coconut source)
        a.comp.__mappend__(b.comp),  #290 (line in Coconut source)
        (tuple(a.size)[0], tuple(b.size)[1]),  #291 (line in Coconut source)
        [_dot(row, column) for row in _rows(a) for column in columns]))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplyMatrices_)  #283 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def multiplyMatricesTransposed(a: Matrix[T.Any], b: Matrix[T.Any]) -> T.Any:  #296 (line in Coconut source)
    """
    multiplyMatricesTransposed :: (Numeric r e, Manifest r e, MonadThrow m) => Matrix r e -> Matrix r e -> m (Matrix D e)
    -- a times the transpose of b, which is a little faster than transposing it first
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(throwing(_times_transposed))(a, b)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiplyMatricesTransposed)  #296 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def _times_transposed(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #304 (line in Coconut source)
    if tuple(a.size)[1] != tuple(b.size)[1]:  #305 (line in Coconut source)
        raise SizeMismatchException(a.size, Sz(*tuple(b.size)[::-1]))  #306 (line in Coconut source)
    rows, others = _rows(a), _rows(b)  #307 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_dot(rows[i], others[j])) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #311 (line in Coconut source)
    else:  #308 (line in Coconut source)
        @_coconut_tco  #308 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #308 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #308 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #308 (line in Coconut source)
                i = _coconut.unmatched  #311 (line in Coconut source)
                j = _coconut.unmatched  #311 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #308 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_0[0]  #308 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_0[1]  #308 (line in Coconut source)
            if _coconut_match_kwargs:  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            i = _coconut_match_set_name_i  #308 (line in Coconut source)
            j = _coconut_match_set_name_j  #308 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #308 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
            return _coconut_tail_call_of(_dot)(rows[i], others[j])  #311 (line in Coconut source)

    return _coconut_tail_call_of(pulled)(  #308 (line in Coconut source)
        a.comp.__mappend__(b.comp),  #309 (line in Coconut source)
        (len(rows), len(others)),  #310 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_dot(rows[i], others[j])) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_transposed)  #304 (line in Coconut source)


multiplyMatrixByVector = throwing(multiplyMatrixByVector_)  #315 (line in Coconut source)
multiplyVectorByMatrix = throwing(multiplyVectorByMatrix_)  #316 (line in Coconut source)
multiplyMatrices = throwing(multiplyMatrices_)  #317 (line in Coconut source)




@_coconut_tco  #329 (line in Coconut source)
def _coconut_op_U21_U2e_U21(a: Vector[T.Any], b: Vector[T.Any]) -> T.Any:  #329 (line in Coconut source)
    """
    (!.!) :: (Numeric r e, Source r e) => Vector r e -> Vector r e -> e
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(dot_)(a, b)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2e_U21)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _coconut_op_U2e_U3e_U3c(m: Matrix[T.Any], v: Vector[T.Any]) -> T.Any:  #336 (line in Coconut source)
    """
    (.><) :: (MonadThrow m, Source (R r) e, Manifest r' e, Numeric r e) => Matrix r e -> Vector r' e -> m (Vector D e)
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(multiplyMatrixByVector)(m, v)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e_U3c)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def _coconut_op_U21_U3e_U3c(m: Matrix[T.Any], v: Vector[T.Any]) -> Vector[T.Any]:  #343 (line in Coconut source)
    """
    (!><) :: (Numeric r e, Source r e) => Matrix r e -> Vector r e -> Vector D e
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(multiplyMatrixByVector_)(m, v)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3e_U3c)  #343 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _coconut_op_U3e_U3c_U2e(v: Vector[T.Any], m: Matrix[T.Any]) -> T.Any:  #350 (line in Coconut source)
    """
    (><.) :: (MonadThrow m, Numeric r e, Manifest r e) => Vector r e -> Matrix r e -> m (Vector r e)
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(multiplyVectorByMatrix)(v, m)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c_U2e)  #350 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def _coconut_op_U3e_U3c_U21(v: Vector[T.Any], m: Matrix[T.Any]) -> Vector[T.Any]:  #357 (line in Coconut source)
    """
    (><!) :: (Numeric r e, Manifest r e) => Vector r e -> Matrix r e -> Vector r e
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(multiplyVectorByMatrix_)(v, m)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U3c_U21)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _coconut_op_U2e_U3e_U3c_U2e(a: Matrix[T.Any], b: Matrix[T.Any]) -> T.Any:  #364 (line in Coconut source)
    """
    (.><.) :: (Numeric r e, Manifest r e, MonadThrow m) => Matrix r e -> Matrix r e -> m (Matrix r e)
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(multiplyMatrices)(a, b)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U3e_U3c_U2e)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def _coconut_op_U21_U3e_U3c_U21(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #371 (line in Coconut source)
    """
    (!><!) :: (Numeric r e, Manifest r e) => Matrix r e -> Matrix r e -> Matrix r e
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(multiplyMatrices_)(a, b)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3e_U3c_U21)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def normL2(arr: _Any) -> float:  #378 (line in Coconut source)
    """
    normL2 :: (FoldNumeric r e, Floating e) => Array r ix e -> e
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_math.sqrt)(_dot(arr.elements(), arr.elements()))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normL2)  #378 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def identityMatrix(n: int) -> Matrix[T.Any]:  #385 (line in Coconut source)
    """
    identityMatrix :: Num e => Sz1 -> Matrix DL e
    """  #388 (line in Coconut source)
    if TYPE_CHECKING:  #389 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(1 if i == j else 0) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #389 (line in Coconut source)
    else:  #389 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #389 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #389 (line in Coconut source)
                _coconut_match_set_name_j = _coconut.unmatched  #389 (line in Coconut source)
                i = _coconut.unmatched  #389 (line in Coconut source)
                j = _coconut.unmatched  #389 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #389 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_1[0]  #389 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_match_temp_1[1]  #389 (line in Coconut source)
            if _coconut_match_kwargs:  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, j))', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            i = _coconut_match_set_name_i  #389 (line in Coconut source)
            j = _coconut_match_set_name_j  #389 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #389 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)
            return 1 if i == j else 0  #389 (line in Coconut source)

    return _coconut_tail_call_of(relabeled)(DL, makeArray(Seq(), (n, n), ((lambda _coconut_lambda_arg_0: ([(1 if i == j else 0) for [i, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(identityMatrix)  #385 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def lowerTriangular(comp: Comp, n: int, func: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], T.Any]) -> Matrix[T.Any]:  #392 (line in Coconut source)
    """
    lowerTriangular :: Num e => Comp -> Sz1 -> (Ix2 -> e) -> Matrix DL e
    -- with 0 above the diagonal
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(relabeled)(DL, makeArray(comp, (n, n), lambda ix: func(ix) if ix[1] <= ix[0] else 0))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerTriangular)  #392 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def upperTriangular(comp: Comp, n: int, func: _coconut.typing.Callable[[(_coconut.typing.Tuple[int, int])], T.Any]) -> Matrix[T.Any]:  #400 (line in Coconut source)
    """
    upperTriangular :: Num e => Comp -> Sz1 -> (Ix2 -> e) -> Matrix DL e
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(relabeled)(DL, makeArray(comp, (n, n), lambda ix: func(ix) if ix[0] <= ix[1] else 0))  #404 (line in Coconut source)


# Functions of each element:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperTriangular)  #400 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def negateA(a: _Any) -> _Any:  #410 (line in Coconut source)
    """
    negateA :: (Index ix, Numeric r e) => Array r ix e -> Array r ix e
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_operator.neg, a)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negateA)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def absA(a: _Any) -> _Any:  #417 (line in Coconut source)
    """
    absA :: (Index ix, Numeric r e) => Array r ix e -> Array r ix e
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(abs, a)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absA)  #417 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def signumA(a: _Any) -> _Any:  #424 (line in Coconut source)
    """
    signumA :: (Index ix, Numeric r e) => Array r ix e -> Array r ix e
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.signum, a)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signumA)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def recipA(a: _Any) -> _Any:  #431 (line in Coconut source)
    """
    recipA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(mapped)((_coconut_left_section(_coconut.operator.truediv, 1)), a)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recipA)  #431 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def expA(a: _Any) -> _Any:  #438 (line in Coconut source)
    """
    expA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.exp, a)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expA)  #438 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def logA(a: _Any) -> _Any:  #445 (line in Coconut source)
    """
    logA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.log, a)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logA)  #445 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def sqrtA(a: _Any) -> _Any:  #452 (line in Coconut source)
    """
    sqrtA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.sqrt, a)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqrtA)  #452 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def sinA(a: _Any) -> _Any:  #459 (line in Coconut source)
    """
    sinA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.sin, a)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinA)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def cosA(a: _Any) -> _Any:  #466 (line in Coconut source)
    """
    cosA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.cos, a)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosA)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def tanA(a: _Any) -> _Any:  #473 (line in Coconut source)
    """
    tanA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.tan, a)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tanA)  #473 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def asinA(a: _Any) -> _Any:  #480 (line in Coconut source)
    """
    asinA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.asin, a)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asinA)  #480 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def acosA(a: _Any) -> _Any:  #487 (line in Coconut source)
    """
    acosA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.acos, a)  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acosA)  #487 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def atanA(a: _Any) -> _Any:  #494 (line in Coconut source)
    """
    atanA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.atan, a)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atanA)  #494 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def sinhA(a: _Any) -> _Any:  #501 (line in Coconut source)
    """
    sinhA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #504 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.sinh, a)  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinhA)  #501 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def coshA(a: _Any) -> _Any:  #508 (line in Coconut source)
    """
    coshA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.cosh, a)  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coshA)  #508 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def tanhA(a: _Any) -> _Any:  #515 (line in Coconut source)
    """
    tanhA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.tanh, a)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tanhA)  #515 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def asinhA(a: _Any) -> _Any:  #522 (line in Coconut source)
    """
    asinhA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.asinh, a)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asinhA)  #522 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def acoshA(a: _Any) -> _Any:  #529 (line in Coconut source)
    """
    acoshA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.acosh, a)  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acoshA)  #529 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def atanhA(a: _Any) -> _Any:  #536 (line in Coconut source)
    """
    atanhA :: (Index ix, NumericFloat r e) => Array r ix e -> Array r ix e
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.atanh, a)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atanhA)  #536 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def truncateA(a: _Any) -> _Any:  #543 (line in Coconut source)
    """
    truncateA :: (Index ix, Source r a, RealFrac a, Integral e) => Array r ix a -> Array D ix e
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.truncate, a)  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncateA)  #543 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def roundA(a: _Any) -> _Any:  #550 (line in Coconut source)
    """
    roundA :: (Index ix, Source r a, RealFrac a, Integral e) => Array r ix a -> Array D ix e
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.round, a)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundA)  #550 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def ceilingA(a: _Any) -> _Any:  #557 (line in Coconut source)
    """
    ceilingA :: (Index ix, Source r a, RealFrac a, Integral e) => Array r ix a -> Array D ix e
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.ceiling, a)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ceilingA)  #557 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def floorA(a: _Any) -> _Any:  #564 (line in Coconut source)
    """
    floorA :: (Index ix, Source r a, RealFrac a, Integral e) => Array r ix a -> Array D ix e
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_num.floor, a)  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(floorA)  #564 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def quotA(a: _Any, b: _Any) -> _Any:  #571 (line in Coconut source)
    """
    quotA :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix e
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(zipped)(_num.quot, a, b)  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotA)  #571 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def remA(a: _Any, b: _Any) -> _Any:  #578 (line in Coconut source)
    """
    remA :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix e
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(zipped)(_num.rem, a, b)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remA)  #578 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def divA(a: _Any, b: _Any) -> _Any:  #585 (line in Coconut source)
    """
    divA :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix e
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(zipped)((_coconut.operator.floordiv), a, b)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divA)  #585 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def modA(a: _Any, b: _Any) -> _Any:  #592 (line in Coconut source)
    """
    modA :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix e
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(zipped)((_coconut.operator.mod), a, b)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modA)  #592 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def quotRemA(a: _Any, b: _Any) -> _Any:  #599 (line in Coconut source)
    """
    quotRemA :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix (e, e)
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(zipped)(_num.quotRem, a, b)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotRemA)  #599 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def divModA(a: _Any, b: _Any) -> _Any:  #606 (line in Coconut source)
    """
    divModA :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix (e, e)
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(zipped)(divmod, a, b)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(divModA)  #606 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def logBaseA(a: _Any, b: _Any) -> _Any:  #613 (line in Coconut source)
    """
    logBaseA :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix e
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(zipped)(_num.logBase, a, b)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logBaseA)  #613 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def atan2A(a: _Any, b: _Any) -> _Any:  #620 (line in Coconut source)
    """
    atan2A :: (Source r1 e, Source r2 e, Index ix) => Array r1 ix e -> Array r2 ix e -> Array D ix e
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(zipped)(_num.atan2, a, b)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atan2A)  #620 (line in Coconut source)


__all__ = [  #627 (line in Coconut source)
    "absA",  #628 (line in Coconut source)
    "acosA",  #629 (line in Coconut source)
    "acoshA",  #630 (line in Coconut source)
    "asinA",  #631 (line in Coconut source)
    "asinhA",  #632 (line in Coconut source)
    "atan2A",  #633 (line in Coconut source)
    "atanA",  #634 (line in Coconut source)
    "atanhA",  #635 (line in Coconut source)
    "ceilingA",  #636 (line in Coconut source)
    "cosA",  #637 (line in Coconut source)
    "coshA",  #638 (line in Coconut source)
    "divA",  #639 (line in Coconut source)
    "divModA",  #640 (line in Coconut source)
    "dot_",  #641 (line in Coconut source)
    "dotM",  #642 (line in Coconut source)
    "expA",  #643 (line in Coconut source)
    "floorA",  #644 (line in Coconut source)
    "identityMatrix",  #645 (line in Coconut source)
    "logA",  #646 (line in Coconut source)
    "logBaseA",  #647 (line in Coconut source)
    "lowerTriangular",  #648 (line in Coconut source)
    "modA",  #649 (line in Coconut source)
    "multiplyMatrices",  #650 (line in Coconut source)
    "multiplyMatrices_",  #651 (line in Coconut source)
    "multiplyMatricesTransposed",  #652 (line in Coconut source)
    "multiplyMatrixByVector",  #653 (line in Coconut source)
    "multiplyMatrixByVector_",  #654 (line in Coconut source)
    "multiplyVectorByMatrix",  #655 (line in Coconut source)
    "multiplyVectorByMatrix_",  #656 (line in Coconut source)
    "negateA",  #657 (line in Coconut source)
    "normL2",  #658 (line in Coconut source)
    "productArrays_",  #659 (line in Coconut source)
    "productArraysM",  #660 (line in Coconut source)
    "quotA",  #661 (line in Coconut source)
    "quotRemA",  #662 (line in Coconut source)
    "recipA",  #663 (line in Coconut source)
    "remA",  #664 (line in Coconut source)
    "roundA",  #665 (line in Coconut source)
    "signumA",  #666 (line in Coconut source)
    "sinA",  #667 (line in Coconut source)
    "sinhA",  #668 (line in Coconut source)
    "sqrtA",  #669 (line in Coconut source)
    "sumArrays_",  #670 (line in Coconut source)
    "sumArraysM",  #671 (line in Coconut source)
    "tanA",  #672 (line in Coconut source)
    "tanhA",  #673 (line in Coconut source)
    "truncateA",  #674 (line in Coconut source)
    "upperTriangular", "_coconut_op_U21_U2b_U21", "_coconut_op_U2e_U2a", "_coconut_op_U21_U3e_U3c_U21", "_coconut_op_U2e_U2b_U2e", "_coconut_op_U2e_U2b", "_coconut_op_U2b_U2e", "_coconut_op_U21_U2d_U21", "_coconut_op_U2e_U2d_U2e", "_coconut_op_U2e_U2d", "_coconut_op_U2d_U2e", "_coconut_op_U21_U2a_U21", "_coconut_op_U2e_U2a_U2e", "_coconut_op_U2a_U2e", "_coconut_op_U21_U2f_U21", "_coconut_op_U2e_U2f_U2e", "_coconut_op_U2e_U2f", "_coconut_op_U2f_U2e", "_coconut_op_U2e_U5e", "_coconut_op_U2e_U5e_U5e", "_coconut_op_U2e_U2a_U2a", "_coconut_op_U21_U2e_U21", "_coconut_op_U2e_U3e_U3c", "_coconut_op_U21_U3e_U3c", "_coconut_op_U3e_U3c_U2e", "_coconut_op_U3e_U3c_U21", "_coconut_op_U2e_U3e_U3c_U2e"]  #675 (line in Coconut source)
