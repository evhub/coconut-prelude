#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf029ba3

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Linear/Matrix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Matrix: matrices, as vectors of rows.

    m = V2(V2(1, 2), V2(3, 4))
    m !* V2(1, 1) == V2(3, 7)
    m !*! identity(V2) == m
    det22(m) == -2
    luSolve(m, V2(5, 6))        # what to multiply m by to get V2(5, 6)

Lists of lists are matrices as well, so they can be of any size.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import itertools as _itertools  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.foldable import toList  #17 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #19 (line in Coconut source)
from prelude.Control.Lens.Setter import set  #20 (line in Coconut source)
from prelude.Data.Distributive import distribute  #21 (line in Coconut source)
from prelude.Linear.Conjugate import conjugate  #22 (line in Coconut source)
from prelude.Linear.Metric import dot  #23 (line in Coconut source)
from prelude.Linear.Quaternion import Quaternion  #24 (line in Coconut source)
from prelude.Linear.Trace import diagonal  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Linear.Trace import frobenius  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Linear.Trace import trace  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Linear.V2 import V2  #26 (line in Coconut source)
from prelude.Linear.V3 import V3  #27 (line in Coconut source)
from prelude.Linear.V3 import cross  #27 (line in Coconut source)
from prelude.Linear.V4 import V4  #28 (line in Coconut source)
from prelude.Linear.V4 import _extended  #28 (line in Coconut source)
from prelude.Linear.V4 import _w  #28 (line in Coconut source)
from prelude.Linear.V4 import _xy  #28 (line in Coconut source)
from prelude.Linear.V4 import _xyz  #28 (line in Coconut source)
from prelude.Linear.V4 import _xyzw  #28 (line in Coconut source)
from prelude.Linear.V4 import point  #28 (line in Coconut source)
from prelude.Linear.V4 import vector  #28 (line in Coconut source)
from prelude.Linear.Vector import _filled  #29 (line in Coconut source)
from prelude.Linear.Vector import liftI2  #29 (line in Coconut source)
from prelude.Linear.Vector import liftU2  #29 (line in Coconut source)
from prelude.Linear.Vector import scaled  #29 (line in Coconut source)
from prelude.Linear.Vector import sumV  #29 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2b_U5e  #30 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2d_U5e  #30 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U2a_U5e  #30 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2a  #30 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2f  #30 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    M22 = _coconut.TypeAliasType("M22", 'V2[V2[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    M22 = _coconut_type_alias('M22', 'V2[V2[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #33 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    M23 = _coconut.TypeAliasType("M23", 'V2[V3[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    M23 = _coconut_type_alias('M23', 'V2[V3[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #34 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    M24 = _coconut.TypeAliasType("M24", 'V2[V4[_coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    M24 = _coconut_type_alias('M24', 'V2[V4[_coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #35 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    M32 = _coconut.TypeAliasType("M32", 'V3[V2[_coconut_typevar_A_3]]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    M32 = _coconut_type_alias('M32', 'V3[V2[_coconut_typevar_A_3]]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #36 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    M33 = _coconut.TypeAliasType("M33", 'V3[V3[_coconut_typevar_A_4]]', type_params=(_coconut_typevar_A_4,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    M33 = _coconut_type_alias('M33', 'V3[V3[_coconut_typevar_A_4]]', _coconut.globals(), None, None, (_coconut_typevar_A_4,))  #37 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    M34 = _coconut.TypeAliasType("M34", 'V3[V4[_coconut_typevar_A_5]]', type_params=(_coconut_typevar_A_5,))  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    M34 = _coconut_type_alias('M34', 'V3[V4[_coconut_typevar_A_5]]', _coconut.globals(), None, None, (_coconut_typevar_A_5,))  #38 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    M42 = _coconut.TypeAliasType("M42", 'V4[V2[_coconut_typevar_A_6]]', type_params=(_coconut_typevar_A_6,))  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    M42 = _coconut_type_alias('M42', 'V4[V2[_coconut_typevar_A_6]]', _coconut.globals(), None, None, (_coconut_typevar_A_6,))  #39 (line in Coconut source)

_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    M43 = _coconut.TypeAliasType("M43", 'V4[V3[_coconut_typevar_A_7]]', type_params=(_coconut_typevar_A_7,))  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    M43 = _coconut_type_alias('M43', 'V4[V3[_coconut_typevar_A_7]]', _coconut.globals(), None, None, (_coconut_typevar_A_7,))  #40 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    M44 = _coconut.TypeAliasType("M44", 'V4[V4[_coconut_typevar_A_8]]', type_params=(_coconut_typevar_A_8,))  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    M44 = _coconut_type_alias('M44', 'V4[V4[_coconut_typevar_A_8]]', _coconut.globals(), None, None, (_coconut_typevar_A_8,))  #41 (line in Coconut source)



# Products and sums:




@_coconut_tco  #57 (line in Coconut source)
def _coconut_op_U21_U2a_U21(m: T.Any, n: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    (!*!) :: (Functor m, Foldable t, Additive t, Additive n, Num a) => m (t a) -> t (n a) -> m (n a)
    -- the product of two matrices
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((lambda row: (_coconut_op_U2a_U21)(row, n)), m)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2a_U21)  #57 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _coconut_op_U21_U2b_U21(m: T.Any, n: T.Any) -> T.Any:  #65 (line in Coconut source)
    """
    (!+!) :: (Additive m, Additive n, Num a) => m (n a) -> m (n a) -> m (n a)
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(liftU2)((_coconut_op_U5e_U2b_U5e), m, n)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2b_U21)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _coconut_op_U21_U2d_U21(m: T.Any, n: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    (!-!) :: (Additive m, Additive n, Num a) => m (n a) -> m (n a) -> m (n a)
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(liftU2)((_coconut_op_U5e_U2d_U5e), m, n)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2d_U21)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _coconut_op_U21_U2a(m: T.Any, v: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    (!*) :: (Functor m, Foldable r, Additive r, Num a) => m (r a) -> r a -> m a
    -- the product of a matrix and a column
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((lambda row: _inner(row, v)), m)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U2a)  #79 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _coconut_op_U2a_U21(v: T.Any, m: T.Any) -> T.Any:  #87 (line in Coconut source)
    """
    (*!) :: (Num a, Foldable t, Additive f, Additive t) => t a -> t (f a) -> f a
    -- the product of a row and a matrix
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(sumV)(liftI2((_coconut_op_U2a_U5e), v, m))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U21)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _coconut_op_U21_U21_U2a(m: T.Any, a: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    (!!*) :: (Functor m, Functor r, Num a) => m (r a) -> a -> m (r a)
    -- each element of a matrix times a number
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((lambda row: (_coconut_op_U5e_U2a)(row, a)), m)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U21_U2a)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _coconut_op_U2a_U21_U21(a: T.Any, m: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    (*!!) :: (Functor m, Functor r, Num a) => a -> m (r a) -> m (r a)
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((lambda row: (_coconut_op_U2a_U5e)(a, row)), m)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U21_U21)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _coconut_op_U21_U21_U2f(m: T.Any, a: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    (!!/) :: (Functor m, Functor r, Fractional a) => m (r a) -> a -> m (r a)
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(fmap)((lambda row: (_coconut_op_U5e_U2f)(row, a)), m)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U21_U2f)  #110 (line in Coconut source)


def _inner(u: T.Any, v: T.Any) -> T.Any:  #117 (line in Coconut source)
    return sum(toList(liftI2((_coconut.operator.mul), u, v)))  #117 (line in Coconut source)


# Making and taking apart matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner)  #117 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def identity(like: T.Any) -> T.Any:  #123 (line in Coconut source)
        """
    identity :: (Num a, Traversable t, Applicative t) => t (t a)
    -- the matrix that changes nothing, with rows of a type, or like a vector:
    --  identity(V3), or identity([0, 0]) for a list of two lists
    """  #123 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('0 like', {"like": 'T.Any', "return": 'T.Any'})  #128 (line in Coconut source)
    def identity(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """
    identity :: (Num a, Traversable t, Applicative t) => t (t a)
    -- the matrix that changes nothing, with rows of a type, or like a vector:
    --  identity(V3), or identity([0, 0]) for a list of two lists
    """  #123 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #123 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #130 (line in Coconut source)
                like = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #130 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, type):  #130 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_0  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                like = _coconut_match_set_name_like  #130 (line in Coconut source)

                return _coconut_tail_call_of(scaled)(like.__pure__(1))  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #131 (line in Coconut source)
                like = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #131 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_1  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                like = _coconut_match_set_name_like  #131 (line in Coconut source)

                return _coconut_tail_call_of(scaled)(fmap(const(1), like))  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def identity:', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def transpose(m: T.Any) -> T.Any:  #134 (line in Coconut source)
        """
    transpose :: (Distributive g, Functor f) => f (g a) -> g (f a)
    -- swaps rows and columns
    """  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'T.Any'})  #138 (line in Coconut source)
    def transpose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    transpose :: (Distributive g, Functor f) => f (g a) -> g (f a)
    -- swaps rows and columns
    """  #134 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #134 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_sentinel  #140 (line in Coconut source)
                rows = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("rows" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rows")  #140 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_match_temp_2  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #140 (line in Coconut source)
                if rows and (isinstance)(rows, list) and (isinstance)(rows[0], list):  #141 (line in Coconut source)

                    return [list(column) for column in zip(*rows)]  #142 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut_match_check_1 = False  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #143 (line in Coconut source)
                m = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #143 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_3  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                m = _coconut_match_set_name_m  #143 (line in Coconut source)

                return _coconut_tail_call_of(distribute)(m)  #143 (line in Coconut source)



        if _coconut_match_check_1 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transpose:', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




@_coconut_tco  #146 (line in Coconut source)
def adjoint(m: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    adjoint :: (Functor m, Distributive n, Conjugate a) => m (n a) -> n (m a)
    -- the transpose, with the conjugate of each element
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(transpose)(fmap(_coconut_partial(fmap, conjugate), m))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjoint)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def column(place: T.Any) -> T.Any:  #154 (line in Coconut source)
    """
    column :: Representable f => LensLike (Context a b) s t a b -> Lens (f s) (f t) (f a) (f b)
    -- the optic of a column, from that of an element of a row: view(column(_x), m)
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(fmap, _coconut_partial(view, place)), lambda m, xs: liftI2(lambda row, x: set(place, x, row), m, xs))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #154 (line in Coconut source)


_m22 = _coconut_forward_compose(_xy, column(_xy))  #162 (line in Coconut source)
_m23 = _coconut_forward_compose(_xy, column(_xyz))  #163 (line in Coconut source)
_m24 = _coconut_forward_compose(_xy, column(_xyzw))  #164 (line in Coconut source)
_m32 = _coconut_forward_compose(_xyz, column(_xy))  #165 (line in Coconut source)
_m33 = _coconut_forward_compose(_xyz, column(_xyz))  #166 (line in Coconut source)
_m34 = _coconut_forward_compose(_xyz, column(_xyzw))  #167 (line in Coconut source)
_m42 = _coconut_forward_compose(_xyzw, column(_xy))  #168 (line in Coconut source)
_m43 = _coconut_forward_compose(_xyzw, column(_xyz))  #169 (line in Coconut source)
_m44 = _coconut_forward_compose(_xyzw, column(_xyzw))  #170 (line in Coconut source)

#: the optic of how far a matrix of homogeneous coordinates moves things
translation = _coconut_forward_compose(_xyz, column(_w))  #173 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def m33_to_m44(m: M33[T.Any]) -> M44[T.Any]:  #176 (line in Coconut source)
    """
    m33_to_m44 :: Num a => M33 a -> M44 a
    -- the same transformation of homogeneous coordinates
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(V4)(vector(m.x), vector(m.y), vector(m.z), point(V3(0, 0, 0)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(m33_to_m44)  #176 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def m43_to_m44(m: M43[T.Any]) -> M44[T.Any]:  #184 (line in Coconut source)
    """
    m43_to_m44 :: Num a => M43 a -> M44 a
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(V4)(vector(m.x), vector(m.y), vector(m.z), point(m.w))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(m43_to_m44)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def fromQuaternion(q: Quaternion[T.Any]) -> M33[T.Any]:  #191 (line in Coconut source)
    """
    fromQuaternion :: Num a => Quaternion a -> M33 a
    -- the matrix of a rotation
    """  #195 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_x_0, _coconut_where_y_0, _coconut_where_z_0 = q._elements()  #201 (line in Coconut source)


    return _coconut_tail_call_of(V3)(  #196 (line in Coconut source)
        V3(1 - 2 * (_coconut_where_y_0 * _coconut_where_y_0 + _coconut_where_z_0 * _coconut_where_z_0), 2 * (_coconut_where_x_0 * _coconut_where_y_0 - _coconut_where_z_0 * _coconut_where_w_0), 2 * (_coconut_where_x_0 * _coconut_where_z_0 + _coconut_where_y_0 * _coconut_where_w_0)),  #197 (line in Coconut source)
        V3(2 * (_coconut_where_x_0 * _coconut_where_y_0 + _coconut_where_z_0 * _coconut_where_w_0), 1 - 2 * (_coconut_where_x_0 * _coconut_where_x_0 + _coconut_where_z_0 * _coconut_where_z_0), 2 * (_coconut_where_y_0 * _coconut_where_z_0 - _coconut_where_x_0 * _coconut_where_w_0)),  #198 (line in Coconut source)
        V3(2 * (_coconut_where_x_0 * _coconut_where_z_0 - _coconut_where_y_0 * _coconut_where_w_0), 2 * (_coconut_where_y_0 * _coconut_where_z_0 + _coconut_where_x_0 * _coconut_where_w_0), 1 - 2 * (_coconut_where_x_0 * _coconut_where_x_0 + _coconut_where_y_0 * _coconut_where_y_0)))  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromQuaternion)  #191 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def mkTransformationMat(m: M33[T.Any], v: V3[T.Any]) -> M44[T.Any]:  #204 (line in Coconut source)
    """
    mkTransformationMat :: Num a => M33 a -> V3 a -> M44 a
    -- does what m does, and then moves by v
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(V4)(_extended(m.x, v.x), _extended(m.y, v.y), _extended(m.z, v.z), V4(0, 0, 0, 1))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTransformationMat)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def mkTransformation(q: Quaternion[T.Any], v: V3[T.Any]) -> M44[T.Any]:  #212 (line in Coconut source)
    """
    mkTransformation :: Num a => Quaternion a -> V3 a -> M44 a
    -- turns by q, and then moves by v
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(mkTransformationMat)(fromQuaternion(q), v)  #217 (line in Coconut source)


# Determinants and inverses of small matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkTransformation)  #212 (line in Coconut source)


def det22(m: M22[T.Any]) -> T.Any:  #223 (line in Coconut source)
    """
    det22 :: Num a => M22 a -> a
    """  #226 (line in Coconut source)
    (_coconut_where_a_0, _coconut_where_b_0), (_coconut_where_c_0, _coconut_where_d_0) = m.x._elements(), m.y._elements()  #228 (line in Coconut source)


    return _coconut_where_a_0 * _coconut_where_d_0 - _coconut_where_b_0 * _coconut_where_c_0  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(det22)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def det33(m: M33[T.Any]) -> T.Any:  #231 (line in Coconut source)
    """
    det33 :: Num a => M33 a -> a
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(dot)(m.x, _cofactors(m).x)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(det33)  #231 (line in Coconut source)


def det44(m: M44[T.Any]) -> T.Any:  #238 (line in Coconut source)
    """
    det44 :: Num a => M44 a -> a
    """  #241 (line in Coconut source)
    _coconut_where_s_0, _coconut_where_c_1 = _minors(m.x, m.y), _minors(m.z, m.w)  #243 (line in Coconut source)


    return _coconut_where_s_0[0] * _coconut_where_c_1[5] - _coconut_where_s_0[1] * _coconut_where_c_1[4] + _coconut_where_s_0[2] * _coconut_where_c_1[3] + _coconut_where_s_0[3] * _coconut_where_c_1[2] - _coconut_where_s_0[4] * _coconut_where_c_1[1] + _coconut_where_s_0[5] * _coconut_where_c_1[0]  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(det44)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def inv22(m: M22[T.Any]) -> M22[T.Any]:  #246 (line in Coconut source)
    """
    inv22 :: Fractional a => M22 a -> M22 a
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U21_U21_U2f))(V2(V2(m.y.y, -m.x.y), V2(-m.y.x, m.x.x)), det22(m))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inv22)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def inv33(m: M33[T.Any]) -> M33[T.Any]:  #253 (line in Coconut source)
    """
    inv33 :: Fractional a => M33 a -> M33 a
    """  #256 (line in Coconut source)
    _coconut_where_cofactors_0 = _cofactors(m)  #258 (line in Coconut source)


    return _coconut_tail_call_of((_coconut_op_U21_U21_U2f))(transpose(_coconut_where_cofactors_0), dot(m.x, _coconut_where_cofactors_0.x))  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inv33)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _cofactors(m: M33[T.Any]) -> M33[T.Any]:  #261 (line in Coconut source)
    return _coconut_tail_call_of(V3)(cross(m.y, m.z), cross(m.z, m.x), cross(m.x, m.y))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cofactors)  #261 (line in Coconut source)


def _minors(p: V4[T.Any], q: V4[T.Any]) -> T.List[T.Any]:  #265 (line in Coconut source)
    """The determinants of each pair of columns of two rows."""  #266 (line in Coconut source)
    return [a * d - b * c for (a, c), (b, d) in _itertools.combinations(list(zip(p._elements(), q._elements())), 2)]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minors)  #265 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def inv44(m: M44[T.Any]) -> M44[T.Any]:  #270 (line in Coconut source)
    """
    inv44 :: Fractional a => M44 a -> M44 a
    """  #273 (line in Coconut source)
    (i00, i01, i02, i03), (i10, i11, i12, i13), (i20, i21, i22, i23), (i30, i31, i32, i33) = (  #274 (line in Coconut source)
        row._elements() for row in m._elements())  #275 (line in Coconut source)
    s0, s1, s2, s3, s4, s5 = _minors(m.x, m.y)  #277 (line in Coconut source)
    c0, c1, c2, c3, c4, c5 = _minors(m.z, m.w)  #278 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U21_U21_U2f))(V4(  #279 (line in Coconut source)
        V4(  #280 (line in Coconut source)
            i11 * c5 - i12 * c4 + i13 * c3,  #281 (line in Coconut source)
            -i01 * c5 + i02 * c4 - i03 * c3,  #282 (line in Coconut source)
            i31 * s5 - i32 * s4 + i33 * s3,  #283 (line in Coconut source)
            -i21 * s5 + i22 * s4 - i23 * s3),  #284 (line in Coconut source)
        V4(  #286 (line in Coconut source)
            -i10 * c5 + i12 * c2 - i13 * c1,  #287 (line in Coconut source)
            i00 * c5 - i02 * c2 + i03 * c1,  #288 (line in Coconut source)
            -i30 * s5 + i32 * s2 - i33 * s1,  #289 (line in Coconut source)
            i20 * s5 - i22 * s2 + i23 * s1),  #290 (line in Coconut source)
        V4(  #292 (line in Coconut source)
            i10 * c4 - i11 * c2 + i13 * c0,  #293 (line in Coconut source)
            -i00 * c4 + i01 * c2 - i03 * c0,  #294 (line in Coconut source)
            i30 * s4 - i31 * s2 + i33 * s0,  #295 (line in Coconut source)
            -i20 * s4 + i21 * s2 - i23 * s0),  #296 (line in Coconut source)
        V4(  #298 (line in Coconut source)
            -i10 * c3 + i11 * c1 - i12 * c0,  #299 (line in Coconut source)
            i00 * c3 - i01 * c1 + i02 * c0,  #300 (line in Coconut source)
            -i30 * s3 + i31 * s1 - i32 * s0,  #301 (line in Coconut source)
            i20 * s3 - i21 * s1 + i22 * s0)),  #302 (line in Coconut source)
        det44(m))  #304 (line in Coconut source)


# LU decomposition, for square matrices of any size:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inv44)  #270 (line in Coconut source)


if TYPE_CHECKING:  #310 (line in Coconut source)
    _Rows = _coconut.TypeAliasType("_Rows", 'T.List[T.List[T.Any]]')  # type: _coconut.typing.TypeAlias  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    _Rows = _coconut_type_alias('_Rows', 'T.List[T.List[T.Any]]', _coconut.globals())  #310 (line in Coconut source)



class _LU(_coconut.typing.NamedTuple("_LU", [("order", 'T.List[int]'), ("lower", '_Rows'), ("upper", '_Rows')])):  #313 (line in Coconut source)
    """
    Columns of the lower matrix (whose rows are in the order that they're in in
    the original) and rows of the upper one, for the rows done so far, whose
    places are in order.
    """  #318 (line in Coconut source)


    __slots__ = ()  #313 (line in Coconut source)
    _coconut_is_data = True  #313 (line in Coconut source)
    __match_args__ = ('order', 'lower', 'upper')  #313 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #313 (line in Coconut source)
    def __eq__(self, other):  #313 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #313 (line in Coconut source)
    def __hash__(self):  #313 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #313 (line in Coconut source)
    if not TYPE_CHECKING:  #313 (line in Coconut source)
        order: T.List[int]  #313 (line in Coconut source)
        lower: _Rows  #313 (line in Coconut source)
        upper: _Rows  #313 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #313 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #313 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #313 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #313 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #313 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (order, lower, upper,) = _coconut.data_field_getters(3)  #313 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('order', 'lower', 'upper'))  #313 (line in Coconut source)

def _rows(m: T.Any) -> _Rows:  #321 (line in Coconut source)
    return [list(toList(row)) for row in toList(m)]  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #321 (line in Coconut source)


def _decompose(rows: _Rows, pivoting: bool) -> _LU:  #324 (line in Coconut source)
    """
    The LU decomposition by Crout's method. With pivoting, each step goes on with
    the row that has the largest number to divide by, which is what makes it
    work for a matrix with a 0 there, and lose less to rounding for others.
    """  #329 (line in Coconut source)
    return reduce(_coconut_partial(_decompose_step, rows, pivoting), range(len(rows)), _LU([], [], []))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decompose)  #324 (line in Coconut source)


def _decompose_step(rows: _Rows, pivoting: bool, so_far: _LU, j: int) -> _LU:  #333 (line in Coconut source)
    order, lower, upper = so_far.order, so_far.lower, so_far.upper  #334 (line in Coconut source)
    column = [  #335 (line in Coconut source)
        0 if i in order else row[j] - sum((l[i] * u[j] for l, u in zip(lower, upper))) for i, row in enumerate(rows)]  #336 (line in Coconut source)
    pivot = max((i for i in range(len(rows)) if i not in order), key=lambda i: abs(column[i])) if pivoting else j  #338 (line in Coconut source)
    divisor = column[pivot]  #339 (line in Coconut source)
    above = [l[pivot] for l in lower]  #340 (line in Coconut source)
    row = [  #341 (line in Coconut source)
        0 if i < j else 1 if i == j or (pivoting and divisor == 0)  #342 (line in Coconut source)
        else (rows[pivot][i] - sum((l * u[i] for l, u in zip(above, upper)))) / divisor  #343 (line in Coconut source)
        for i in range(len(rows))]  #344 (line in Coconut source)
    return _LU(order + [pivot,], lower + [column,], upper + [row,])  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decompose_step)  #333 (line in Coconut source)


def lu(m: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #349 (line in Coconut source)
    """
    lu :: (Num a, Fractional a, ...) => m (m a) -> (m (m a), m (m a))
    -- a lower triangular matrix and an upper one (with 1s along its diagonal)
    --  whose product is m. There may not be one, and then this divides by 0;
    --  the functions below swap rows around, so they don't need there to be.
    """  #355 (line in Coconut source)
    _coconut_where_parts_0 = _decompose(_rows(m), pivoting=False)  #357 (line in Coconut source)


    return (_like(m, [list(row) for row in zip(*_coconut_where_parts_0.lower)]), _like(m, _coconut_where_parts_0.upper))  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lu)  #349 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _like(m: T.Any, rows: _Rows) -> T.Any:  #360 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(m, [_filled(row, items) for row, items in zip(toList(m), rows)])  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like)  #360 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def forwardSub(m: T.Any, v: T.Any) -> T.Any:  #364 (line in Coconut source)
    """
    forwardSub :: (Num a, Fractional a, ...) => m (m a) -> m a -> m a
    -- solves m !* x == v for x, where m is lower triangular
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(v, _forward(_rows(m), list(toList(v))))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forwardSub)  #364 (line in Coconut source)


def _forward(rows: _Rows, v: T.List[T.Any]) -> T.List[T.Any]:  #372 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_lambda_0 = (lambda xs, _coconut_lambda_arg_1: ([(xs + [(y - sum(map((_coconut.operator.mul), rows[i], xs))) / rows[i][i],]) for [i, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #374 (line in Coconut source)
    else:  #373 (line in Coconut source)
        @_coconut_match_params('2 xs, _coconut_match_arg_1')  #373 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)
            _coconut_match_check_2 = False  #373 (line in Coconut source)
            if TYPE_CHECKING:  #373 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #373 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #373 (line in Coconut source)
                xs = _coconut_sentinel  #373 (line in Coconut source)
                i = _coconut_sentinel  #373 (line in Coconut source)
                y = _coconut_sentinel  #373 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #373 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #373 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #373 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #373 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_4[0]  #373 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[1]  #373 (line in Coconut source)
                    if not _coconut_match_kwargs:  #373 (line in Coconut source)
                        _coconut_match_check_2 = True  #373 (line in Coconut source)
            if _coconut_match_check_2:  #373 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #373 (line in Coconut source)
                i = _coconut_match_set_name_i  #373 (line in Coconut source)
                y = _coconut_match_set_name_y  #373 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #373 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (xs, (i, y)) => xs + [(y - sum(map((*), rows[i], xs))) / rows[i][i]]),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)
            if _coconut_match_check_2 is False:  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (xs, (i, y)) => xs + [(y - sum(map((*), rows[i], xs))) / rows[i][i]]),', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)
            return xs + [(y - sum(map((_coconut.operator.mul), rows[i], xs))) / rows[i][i],]  #374 (line in Coconut source)

    return reduce(  #373 (line in Coconut source)
        (((lambda xs, _coconut_lambda_arg_1: ([(xs + [(y - sum(map((_coconut.operator.mul), rows[i], xs))) / rows[i][i],]) for [i, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #374 (line in Coconut source)
        enumerate(v), [])  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forward)  #372 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def backwardSub(m: T.Any, v: T.Any) -> T.Any:  #380 (line in Coconut source)
    """
    backwardSub :: (Num a, Fractional a, ...) => m (m a) -> m a -> m a
    -- solves m !* x == v for x, where m is upper triangular
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(v, _backward(_rows(m), list(toList(v))))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backwardSub)  #380 (line in Coconut source)


def _backward(rows: _Rows, v: T.List[T.Any]) -> T.List[T.Any]:  #388 (line in Coconut source)
    if TYPE_CHECKING:  #389 (line in Coconut source)
        _coconut_lambda_1 = (lambda xs, _coconut_lambda_arg_1: ([([(y - sum(map((_coconut.operator.mul), rows[i][i + 1:], xs))) / rows[i][i], *xs]) for [i, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #390 (line in Coconut source)
    else:  #389 (line in Coconut source)
        @_coconut_match_params('2 xs, _coconut_match_arg_1')  #389 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #389 (line in Coconut source)
            _coconut_match_check_3 = False  #389 (line in Coconut source)
            if TYPE_CHECKING:  #389 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #389 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #389 (line in Coconut source)
                xs = _coconut_sentinel  #389 (line in Coconut source)
                i = _coconut_sentinel  #389 (line in Coconut source)
                y = _coconut_sentinel  #389 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #389 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #389 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #389 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #389 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_5[0]  #389 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5[1]  #389 (line in Coconut source)
                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                        _coconut_match_check_3 = True  #389 (line in Coconut source)
            if _coconut_match_check_3:  #389 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #389 (line in Coconut source)
                i = _coconut_match_set_name_i  #389 (line in Coconut source)
                y = _coconut_match_set_name_y  #389 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #389 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (xs, (i, y)) => [(y - sum(map((*), rows[i][i + 1 :], xs))) / rows[i][i], *xs]),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)
            if _coconut_match_check_3 is False:  #389 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def (xs, (i, y)) => [(y - sum(map((*), rows[i][i + 1 :], xs))) / rows[i][i], *xs]),', _coconut_match_args, _coconut_match_kwargs)  #389 (line in Coconut source)
            return [(y - sum(map((_coconut.operator.mul), rows[i][i + 1:], xs))) / rows[i][i], *xs]  #390 (line in Coconut source)

    return reduce(  #389 (line in Coconut source)
        (((lambda xs, _coconut_lambda_arg_1: ([([(y - sum(map((_coconut.operator.mul), rows[i][i + 1:], xs))) / rows[i][i], *xs]) for [i, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #390 (line in Coconut source)
        reversed(list(enumerate(v))), [])  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_backward)  #388 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def _solve(parts: _LU, v: T.List[T.Any]) -> T.List[T.Any]:  #396 (line in Coconut source)
    _coconut_where_lower_0 = [[l[i] for l in parts.lower] for i in parts.order]  #398 (line in Coconut source)


    return _coconut_tail_call_of(_backward)(parts.upper, _forward(_coconut_where_lower_0, [v[i] for i in parts.order]))  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solve)  #396 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def luSolve(m: T.Any, v: T.Any) -> T.Any:  #401 (line in Coconut source)
    """
    luSolve :: (Num a, Fractional a, ...) => m (m a) -> m a -> m a
    -- solves m !* x == v for x
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(v, _solve(_decompose(_rows(m), pivoting=True), list(toList(v))))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luSolve)  #401 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def luInv(m: T.Any) -> T.Any:  #409 (line in Coconut source)
    """
    luInv :: (Num a, Fractional a, ...) => m (m a) -> m (m a)
    -- the inverse
    """  #413 (line in Coconut source)
    _coconut_where_rows_0 = _rows(m)  #415 (line in Coconut source)
    _coconut_where_parts_1 = _decompose(_coconut_where_rows_0, pivoting=True)  #416 (line in Coconut source)
    _coconut_where_columns_0 = [_solve(_coconut_where_parts_1, column) for column in _rows(identity(_coconut_where_rows_0))]  #417 (line in Coconut source)


    return _coconut_tail_call_of(_like)(m, [list(row) for row in zip(*_coconut_where_columns_0)])  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(luInv)  #409 (line in Coconut source)


def luDet(m: T.Any) -> T.Any:  #420 (line in Coconut source)
    """
    luDet :: (Num a, Fractional a, ...) => m (m a) -> a
    -- the determinant
    """  #424 (line in Coconut source)
    _coconut_where_parts_2 = _decompose(_rows(m), pivoting=True)  #426 (line in Coconut source)


    return reduce((_coconut.operator.mul), [l[i] for l, i in zip(_coconut_where_parts_2.lower, _coconut_where_parts_2.order)], _sign(_coconut_where_parts_2.order))  #425 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(luDet)  #420 (line in Coconut source)


def _sign(order: T.List[int]) -> int:  #429 (line in Coconut source)
    """1 for an order that takes an even number of swaps, and -1 for one that takes an odd number."""  #430 (line in Coconut source)
    return -1 if sum((i > j for i, j in _itertools.combinations(order, 2))) % 2 else 1  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #429 (line in Coconut source)


luFinite = lu  #434 (line in Coconut source)
forwardSubFinite = forwardSub  #435 (line in Coconut source)
backwardSubFinite = backwardSub  #436 (line in Coconut source)
luSolveFinite = luSolve  #437 (line in Coconut source)
luInvFinite = luInv  #438 (line in Coconut source)
luDetFinite = luDet  #439 (line in Coconut source)


__all__ = [  #442 (line in Coconut source)
    "M22",  #443 (line in Coconut source)
    "M23",  #444 (line in Coconut source)
    "M24",  #445 (line in Coconut source)
    "M32",  #446 (line in Coconut source)
    "M33",  #447 (line in Coconut source)
    "M34",  #448 (line in Coconut source)
    "M42",  #449 (line in Coconut source)
    "M43",  #450 (line in Coconut source)
    "M44",  #451 (line in Coconut source)
    "_m22",  #452 (line in Coconut source)
    "_m23",  #453 (line in Coconut source)
    "_m24",  #454 (line in Coconut source)
    "_m32",  #455 (line in Coconut source)
    "_m33",  #456 (line in Coconut source)
    "_m34",  #457 (line in Coconut source)
    "_m42",  #458 (line in Coconut source)
    "_m43",  #459 (line in Coconut source)
    "_m44",  #460 (line in Coconut source)
    "trace",  #461 (line in Coconut source)
    "diagonal",  #462 (line in Coconut source)
    "frobenius",  #463 (line in Coconut source)
    "identity",  #464 (line in Coconut source)
    "transpose",  #465 (line in Coconut source)
    "adjoint",  #466 (line in Coconut source)
    "column",  #467 (line in Coconut source)
    "translation",  #468 (line in Coconut source)
    "m33_to_m44",  #469 (line in Coconut source)
    "m43_to_m44",  #470 (line in Coconut source)
    "fromQuaternion",  #471 (line in Coconut source)
    "mkTransformationMat",  #472 (line in Coconut source)
    "mkTransformation",  #473 (line in Coconut source)
    "det22",  #474 (line in Coconut source)
    "det33",  #475 (line in Coconut source)
    "det44",  #476 (line in Coconut source)
    "inv22",  #477 (line in Coconut source)
    "inv33",  #478 (line in Coconut source)
    "inv44",  #479 (line in Coconut source)
    "lu",  #480 (line in Coconut source)
    "forwardSub",  #481 (line in Coconut source)
    "backwardSub",  #482 (line in Coconut source)
    "luSolve",  #483 (line in Coconut source)
    "luInv",  #484 (line in Coconut source)
    "luDet",  #485 (line in Coconut source)
    "luFinite",  #486 (line in Coconut source)
    "forwardSubFinite",  #487 (line in Coconut source)
    "backwardSubFinite",  #488 (line in Coconut source)
    "luSolveFinite",  #489 (line in Coconut source)
    "luInvFinite",  #490 (line in Coconut source)
    "luDetFinite", "_coconut_op_U21_U2a_U21", "_coconut_op_U21_U2b_U21", "_coconut_op_U21_U2d_U21", "_coconut_op_U21_U2a", "_coconut_op_U2a_U21", "_coconut_op_U21_U21_U2a", "_coconut_op_U2a_U21_U21", "_coconut_op_U21_U21_U2f"]  #491 (line in Coconut source)
