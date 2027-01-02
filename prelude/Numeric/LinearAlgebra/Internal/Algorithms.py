#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7eba64d4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Numeric/LinearAlgebra/Internal/Algorithms.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
hmatrix's functions of whole matrices: linear systems, decompositions, norms, and functions of
matrices, which Decompositions does the work for.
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



import math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal import Decompositions as _D  #10 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cols  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cmap  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import complex_  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import diag  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import diagRect  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import dropColumns  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fliprl  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import flipud  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import flatten_  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromColumns  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromLists  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import ident_  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Matrix  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import mXm  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import one_like  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import outer  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import rows  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import shSize  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import takeColumns  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import takeDiag  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toColumns  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import tr  #11 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Vector  #11 (line in Coconut source)


#: The machine precision of a float, as GNU Octave has it.
eps: float = 2.22044604925031e-16  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: 1 + 0.5 * peps == 1, and 1 + 0.6 * peps != 1.
peps: float = 2.0**-52  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _dividing(m: Matrix[T.Any]) -> Matrix[T.Any]:  #46 (line in Coconut source)
    """m, whose elements can be divided: ints become floats."""  #47 (line in Coconut source)
    if any(((_coconut.isinstance)(x, int) for x in flatten_(m))):  #48 (line in Coconut source)
        return _coconut_tail_call_of(m._over)(float)  #48 (line in Coconut source)
    return m  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dividing)  #46 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _floating(m: Matrix[T.Any]) -> Matrix[T.Any]:  #51 (line in Coconut source)
    """m, whose elements are floats or complex numbers."""  #52 (line in Coconut source)
    if all(((_coconut.isinstance)(x, (float, complex)) for x in flatten_(m))):  #55 (line in Coconut source)
        return m  #55 (line in Coconut source)
    return _coconut_tail_call_of(m._over)(float)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floating)  #51 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _made(found: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]], width: int) -> Matrix[T.Any]:  #60 (line in Coconut source)
    """A matrix from its rows."""  #61 (line in Coconut source)
    if found and width:  #62 (line in Coconut source)
        return _coconut_tail_call_of(fromLists)(found)  #62 (line in Coconut source)
    return _coconut_tail_call_of(Matrix)(((),) * len(found), width)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _from_vectors(found: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]], n: int) -> Matrix[T.Any]:  #65 (line in Coconut source)
    """A matrix whose columns are vectors with n elements."""  #66 (line in Coconut source)
    if found:  #67 (line in Coconut source)
        return _coconut_tail_call_of(fromColumns)([Vector(xs) for xs in found])  #67 (line in Coconut source)
    return _coconut_tail_call_of(Matrix)(((),) * n, 0)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_vectors)  #65 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _square(name: str, m: Matrix[T.Any]) -> Matrix[T.Any]:  #70 (line in Coconut source)
    """m, if it's square."""  #71 (line in Coconut source)
    if rows(m) == cols(m):  #72 (line in Coconut source)
        return m  #72 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{name} of nonsquare {shSize(m)} matrix")  #72 (line in Coconut source)


# Hermitian matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_square)  #70 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Herm(_coconut.data_ops, _coconut.typing.Tuple['Matrix[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
        __match_args__ = ('unSym',)  #78 (line in Coconut source)
        def __new__(cls, unSym: 'Matrix[_coconut_typevar_A_0]'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def unSym(self) -> 'Matrix[_coconut_typevar_A_0]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Herm(_coconut.NamedTuple("Herm", [("unSym", 'Matrix[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Herm(_coconut_data_fields_Herm[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #78 (line in Coconut source)
    """
    newtype Herm t
    -- a matrix that's known to be symmetric, or Hermitian if it's complex, which sym, mTm, and
    --  trustSym make
    """  #83 (line in Coconut source)

    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('unSym',)  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        unSym: Matrix[_coconut_typevar_A_0]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSym,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

    def __add__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #85 (line in Coconut source)
        return (Herm(self.unSym + other.unSym) if (_coconut.isinstance)(other, Herm) else NotImplemented)  # type: ignore[override]  #85 (line in Coconut source)


    def __mul__(self, x: T.Any) -> T.Any:  # type: ignore[override]  #89 (line in Coconut source)
        return Herm(self.unSym * x)  # type: ignore[override]  #89 (line in Coconut source)


    def __rmul__(self, x: T.Any) -> T.Any:  # type: ignore[override]  #91 (line in Coconut source)
        return Herm(self.unSym * x)  # type: ignore[override]  #91 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSym',))  # type: ignore[override]  #91 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #94 (line in Coconut source)

def unSym(h: Herm[_coconut_typevar_A_1]) -> Matrix[_coconut_typevar_A_1]:  #94 (line in Coconut source)
    """
    unSym :: Herm t -> Matrix t
    """  #97 (line in Coconut source)
    return h.unSym  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unSym)  #94 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #101 (line in Coconut source)

def trustSym(m: Matrix[_coconut_typevar_A_2]) -> Herm[_coconut_typevar_A_2]:  #101 (line in Coconut source)
    """
    trustSym :: Matrix t -> Herm t
    -- a matrix that really is Hermitian: only half of it will be looked at
    """  #105 (line in Coconut source)
    return Herm(m)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trustSym)  #101 (line in Coconut source)


def sym(m: Matrix[T.Any]) -> Herm[T.Any]:  #109 (line in Coconut source)
    """
    sym :: Field t => Matrix t -> Herm t
    -- (m + tr(m)) / 2
    """  #113 (line in Coconut source)
    return Herm((tr(m) + m) * 0.5)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sym)  #109 (line in Coconut source)


def mTm(m: Matrix[T.Any]) -> Herm[T.Any]:  #117 (line in Coconut source)
    """
    mTm :: Numeric t => Matrix t -> Herm t
    -- tr(m) <> m
    """  #121 (line in Coconut source)
    return Herm(mXm(tr(m), m))  #122 (line in Coconut source)


# Linear systems:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mTm)  #117 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #128 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_LU(_coconut.typing.Tuple['Matrix[_coconut_typevar_A_3]', '_coconut.typing.Sequence[int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #128 (line in Coconut source)
        __match_args__ = ('factors', 'swaps')  #128 (line in Coconut source)
        def __new__(cls, factors: 'Matrix[_coconut_typevar_A_3]', swaps: '_coconut.typing.Sequence[int]'):  #128 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def factors(self) -> 'Matrix[_coconut_typevar_A_3]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def swaps(self) -> '_coconut.typing.Sequence[int]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_LU(_coconut.NamedTuple("LU", [("factors", 'Matrix[_coconut_typevar_A_3]'), ("swaps", '_coconut.typing.Sequence[int]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class LU(_coconut_data_fields_LU[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #128 (line in Coconut source)
    """
    data LU t = LU (Matrix t) [Int]
    -- an LU decomposition, as luPacked gives it to luSolve
    """  #132 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('factors', 'swaps')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        factors: Matrix[_coconut_typevar_A_3]  #128 (line in Coconut source)
        swaps: _coconut.typing.Sequence[int]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (factors, swaps,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('factors', 'swaps'))  #128 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #135 (line in Coconut source)
if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_LDL(_coconut.typing.Tuple['Matrix[_coconut_typevar_A_4]', '_coconut.typing.Sequence[int]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #135 (line in Coconut source)
        __match_args__ = ('factors', 'swaps')  #135 (line in Coconut source)
        def __new__(cls, factors: 'Matrix[_coconut_typevar_A_4]', swaps: '_coconut.typing.Sequence[int]'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def factors(self) -> 'Matrix[_coconut_typevar_A_4]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def swaps(self) -> '_coconut.typing.Sequence[int]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    class _coconut_data_fields_LDL(_coconut.NamedTuple("LDL", [("factors", 'Matrix[_coconut_typevar_A_4]'), ("swaps", '_coconut.typing.Sequence[int]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #135 (line in Coconut source)
        __slots__ = ()  #135 (line in Coconut source)
class LDL(_coconut_data_fields_LDL[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #135 (line in Coconut source)
    """
    data LDL t = LDL (Matrix t) [Int]
    -- an LDL decomposition, as ldlPacked gives it to ldlSolve
    """  #139 (line in Coconut source)


    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('factors', 'swaps')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        factors: Matrix[_coconut_typevar_A_4]  #135 (line in Coconut source)
        swaps: _coconut.typing.Sequence[int]  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (factors, swaps,) = _coconut.data_field_getters(2)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('factors', 'swaps'))  #135 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    class _coconut_data_fields_QR(_coconut.typing.Tuple['Matrix[_coconut_typevar_A_5]', 'Vector[_coconut_typevar_A_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #142 (line in Coconut source)
        __match_args__ = ('factors', 'taus')  #142 (line in Coconut source)
        def __new__(cls, factors: 'Matrix[_coconut_typevar_A_5]', taus: 'Vector[_coconut_typevar_A_5]'):  #142 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def factors(self) -> 'Matrix[_coconut_typevar_A_5]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def taus(self) -> 'Vector[_coconut_typevar_A_5]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    class _coconut_data_fields_QR(_coconut.NamedTuple("QR", [("factors", 'Matrix[_coconut_typevar_A_5]'), ("taus", 'Vector[_coconut_typevar_A_5]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #142 (line in Coconut source)
        __slots__ = ()  #142 (line in Coconut source)
class QR(_coconut_data_fields_QR[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #142 (line in Coconut source)
    """
    data QR t = QR (Matrix t) (Vector t)
    -- a QR decomposition, as qrRaw gives it to qrgr
    """  #146 (line in Coconut source)


    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('factors', 'taus')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        factors: Matrix[_coconut_typevar_A_5]  #142 (line in Coconut source)
        taus: Vector[_coconut_typevar_A_5]  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (factors, taus,) = _coconut.data_field_getters(2)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('factors', 'taus'))  #142 (line in Coconut source)

class _coconut_union_UpLo(_coconut.union_base):  #149 (line in Coconut source)
    """
    data UpLo = Lower | Upper
    -- which half of a matrix there is
    """  #153 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Lower], _coconut.typing.Type[Upper]], ...]]'  #149 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UpLo]]'  #149 (line in Coconut source)
    else:  #149 (line in Coconut source)
        _coconut_union_variants = ('Lower', 'Upper')  #149 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UpLo = _coconut.class_named(_coconut_py_str('UpLo'))(_coconut_union_UpLo)  #149 (line in Coconut source)
class Lower(_coconut_union_UpLo, _coconut.collections.namedtuple("Lower", ()), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

class Upper(_coconut_union_UpLo, _coconut.collections.namedtuple("Upper", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)



if TYPE_CHECKING:  #149 (line in Coconut source)
    UpLo: _coconut.typing.TypeAlias = Lower | Upper  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    _coconut_union_UpLo.__union_variants__ = (Lower, Upper)  #149 (line in Coconut source)
    _coconut_union_UpLo.__union__ = _coconut_union_UpLo  #149 (line in Coconut source)
    UpLo = _coconut_union_UpLo  #149 (line in Coconut source)

def luPacked(m: Matrix[T.Any]) -> LU[T.Any]:  #158 (line in Coconut source)
    """
    luPacked :: Field t => Matrix t -> LU t
    """  #161 (line in Coconut source)
    _coconut_where_found_0, _coconut_where_swaps_0 = _D.lu(_dividing(m).elements)  #163 (line in Coconut source)


    return LU(_made(_coconut_where_found_0, cols(m)), _coconut_where_swaps_0)  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(luPacked)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def luSolve(lup: LU[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #166 (line in Coconut source)
    """
    luSolve :: Field t => LU t -> Matrix t -> Matrix t
    -- solves a system for each column of b
    """  #170 (line in Coconut source)
    if _D.is_singular(lup.factors.elements):  #173 (line in Coconut source)
        return _coconut_tail_call_of(error)("luSolve: the matrix is singular")  #172 (line in Coconut source)
    return _coconut_tail_call_of(_made)(  #174 (line in Coconut source)
            _D.lu_solve(lup.factors.elements, lup.swaps, _dividing(b).elements), cols(b))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luSolve)  #166 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def linearSolve(a: Matrix[T.Any], b: Matrix[T.Any]) -> Maybe[Matrix[T.Any]]:  #180 (line in Coconut source)
    """
    linearSolve :: Field t => Matrix t -> Matrix t -> Maybe (Matrix t)
    -- x, where a <> x is b, unless a is singular
    """  #184 (line in Coconut source)
    if rows(a) != rows(b):  #185 (line in Coconut source)
        raise ValueError(f"linearSolve: {shSize(a)} with {shSize(b)}")  #186 (line in Coconut source)
    lup = luPacked(_square("linearSolve", a))  #187 (line in Coconut source)
    if _D.is_singular(lup.factors.elements):  #189 (line in Coconut source)
        return nothing  #189 (line in Coconut source)
    return _coconut_tail_call_of(Just)(luSolve(lup, b))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearSolve)  #180 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def gaussElim(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #193 (line in Coconut source)
    """
    gaussElim :: (Fractional t, ...) => Matrix t -> Matrix t -> Matrix t
    -- linearSolve, with an error if a is singular
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(luSolve)(luPacked(_square("gaussElim", a)), b)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gaussElim)  #193 (line in Coconut source)


def ldlPacked(h: Herm[T.Any]) -> LDL[T.Any]:  #201 (line in Coconut source)
    """
    ldlPacked :: Field t => Herm t -> LDL t
    """  #204 (line in Coconut source)
    _coconut_where_found_1, _coconut_where_swaps_1 = _D.ldl(_floating(h.unSym).elements)  #206 (line in Coconut source)


    return LDL(_made(_coconut_where_found_1, cols(h.unSym)), _coconut_where_swaps_1)  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ldlPacked)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def ldlSolve(packed: LDL[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #209 (line in Coconut source)
    """
    ldlSolve :: Field t => LDL t -> Matrix t -> Matrix t
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_made)(  #213 (line in Coconut source)
        _D.ldl_solve(packed.factors.elements, packed.swaps, _floating(b).elements),  #214 (line in Coconut source)
        cols(b))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ldlSolve)  #209 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def cholSolve(c: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #219 (line in Coconut source)
    """
    cholSolve :: Field t => Matrix t -> Matrix t -> Matrix t
    -- solves a system whose matrix's chol is c
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_made)(  #224 (line in Coconut source)
        _D.backward(c.elements, _D.forward(tr(c).elements, _dividing(b).elements)),  #225 (line in Coconut source)
        cols(b))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cholSolve)  #219 (line in Coconut source)


if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def triSolve(half: UpLo, a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #230 (line in Coconut source)
        """
    triSolve :: Field t => UpLo -> Matrix t -> Matrix t -> Matrix t
    -- solves a system whose matrix has zeros in one half, which isn't looked at
    """  #230 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #230 (line in Coconut source)
            if _coconut.isinstance(half, Lower) or _coconut.isinstance(half, Upper):  #230 (line in Coconut source)
                pass  #230 (line in Coconut source)
            else:  #230 (line in Coconut source)
                _coconut.match_must_be_total(half)  #230 (line in Coconut source)
        if _coconut.isinstance(half, Lower):  #236 (line in Coconut source)
            return _made(  #236 (line in Coconut source)
                _D.forward(_dividing(a).elements, _dividing(b).elements), cols(b))  #237 (line in Coconut source)
        if _coconut.isinstance(half, Upper):  #239 (line in Coconut source)
            return _made(  #239 (line in Coconut source)
                _D.backward(_dividing(a).elements, _dividing(b).elements), cols(b))  #240 (line in Coconut source)


        raise _coconut.NotImplementedError  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('1 half, a, b', {"half": 'UpLo', "a": 'Matrix[T.Any]', "b": 'Matrix[T.Any]', "return": 'Matrix[T.Any]'})  #230 (line in Coconut source)
    def triSolve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)
        """
    triSolve :: Field t => UpLo -> Matrix t -> Matrix t -> Matrix t
    -- solves a system whose matrix has zeros in one half, which isn't looked at
    """  #230 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #230 (line in Coconut source)
        if not _coconut_match_check_0:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #236 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Lower):  #236 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Lower and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Lower, 'Lower', 0)  #236 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1  #236 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_2  #236 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_0 = True  #236 (line in Coconut source)
            if _coconut_match_check_0:  #236 (line in Coconut source)
                a = _coconut_match_set_name_a  #236 (line in Coconut source)
                b = _coconut_match_set_name_b  #236 (line in Coconut source)

                return _coconut_tail_call_of(_made)(  #236 (line in Coconut source)
                    _D.forward(_dividing(a).elements, _dividing(b).elements), cols(b))  #237 (line in Coconut source)

        if not _coconut_match_check_0:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #239 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Upper):  #239 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Upper and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, Upper, 'Upper', 0)  #239 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5  #239 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_6  #239 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_match_check_0:  #239 (line in Coconut source)
                a = _coconut_match_set_name_a  #239 (line in Coconut source)
                b = _coconut_match_set_name_b  #239 (line in Coconut source)

                return _coconut_tail_call_of(_made)(  #239 (line in Coconut source)
                    _D.backward(_dividing(a).elements, _dividing(b).elements), cols(b))  #240 (line in Coconut source)



        if _coconut_match_check_0 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def triSolve', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)




@_coconut_tco  #244 (line in Coconut source)
def triDiagSolve(  #244 (line in Coconut source)
    lower: Vector[T.Any],  #245 (line in Coconut source)
    d: Vector[T.Any],  #246 (line in Coconut source)
    upper: Vector[T.Any],  #247 (line in Coconut source)
    b: Matrix[T.Any]  #248 (line in Coconut source)
    ) -> Matrix[T.Any]:  #249 (line in Coconut source)
    """
    triDiagSolve :: Field t => Vector t -> Vector t -> Vector t -> Matrix t -> Matrix t
    -- solves a system whose matrix only has a diagonal and what's just below and above it
    """  #253 (line in Coconut source)
    if len(lower) == len(upper) == len(d) - 1 and rows(b) == len(d):  #258 (line in Coconut source)
        return _coconut_tail_call_of(_made)(  #255 (line in Coconut source)
                _D.tridiagonal_solve(lower, d, upper, _dividing(b).elements), cols(b))  #256 (line in Coconut source)
    return _coconut_tail_call_of(error)("triDiagSolve: the sizes don't fit together")  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triDiagSolve)  #244 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def linearSolveLS(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #263 (line in Coconut source)
    """
    linearSolveLS :: Field t => Matrix t -> Matrix t -> Matrix t
    -- the x whose a <> x is nearest to b, or the least of those where a <> x is b; linearSolveSVD
    --  is for a matrix whose rank is less than its rows and its columns
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_made)(_D.least_squares(_floating(a).elements, _floating(b).elements), cols(b))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearSolveLS)  #263 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def linearSolveSVD(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #272 (line in Coconut source)
    """
    linearSolveSVD :: Field t => Matrix t -> Matrix t -> Matrix t
    -- linearSolveLS, for any matrix
    """  #276 (line in Coconut source)
    u, s, v = compactSVD(a)  #277 (line in Coconut source)
    return _coconut_tail_call_of(mXm)(v, mXm(tr(u), b) / fromColumns([s,]))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearSolveSVD)  #272 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut.typing.overload  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def lSDiv(a: Matrix[T.Any], b: Vector[T.Any]) -> Vector[T.Any]:  #281 (line in Coconut source)
        """
    (<\\>) :: (LSDiv c, Field t) => Matrix t -> c t -> c t
    -- linearSolveSVD, where b can also be a Vector
    """  #281 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
        if _coconut.is_instance(b, _coconut_case_instance_0):  #288 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Vector[T.Any], None)), Vector) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))), _coconut.typing.cast(Vector[T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
            _coconut_case_b_0 = b  #288 (line in Coconut source)
            return flatten_(linearSolveSVD(a, fromColumns([_coconut_case_b_0,])))  #288 (line in Coconut source)
        raise _coconut.NotImplementedError  #289 (line in Coconut source)
    @_coconut.typing.overload  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def lSDiv(a: Matrix[T.Any], b: Matrix[T.Any]) -> Matrix[T.Any]:  #281 (line in Coconut source)
        """
    (<\\>) :: (LSDiv c, Field t) => Matrix t -> c t -> c t
    -- linearSolveSVD, where b can also be a Vector
    """  #281 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
        if _coconut.is_instance(b, _coconut_case_instance_1):  #288 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Matrix[T.Any], None)), Vector) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))), _coconut.typing.cast(Matrix[T.Any], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Vector[T.Any], None)), Vector) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Vector[T.Any], None)), _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
            _coconut_case_b_0 = b  #288 (line in Coconut source)
            return flatten_(linearSolveSVD(a, fromColumns([_coconut_case_b_0,])))  #288 (line in Coconut source)
        return linearSolveSVD(a, b)  #289 (line in Coconut source)


    @_coconut_tco  #281 (line in Coconut source)
    def lSDiv(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    (<\\>) :: (LSDiv c, Field t) => Matrix t -> c t -> c t
    -- linearSolveSVD, where b can also be a Vector
    """  #281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #281 (line in Coconut source)
    def lSDiv(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    (<\\>) :: (LSDiv c, Field t) => Matrix t -> c t -> c t
    -- linearSolveSVD, where b can also be a Vector
    """  #281 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #281 (line in Coconut source)
        if not _coconut_match_check_1:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #288 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #288 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_8  #288 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, Vector):  #288 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_9  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                a = _coconut_match_set_name_a  #288 (line in Coconut source)
                b = _coconut_match_set_name_b  #288 (line in Coconut source)

                return _coconut_tail_call_of(flatten_)(linearSolveSVD(a, fromColumns([b,])))  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #289 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #289 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_10  #289 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_11  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                a = _coconut_match_set_name_a  #289 (line in Coconut source)
                b = _coconut_match_set_name_b  #289 (line in Coconut source)

                return _coconut_tail_call_of(linearSolveSVD)(a, b)  #289 (line in Coconut source)



        if _coconut_match_check_1 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lSDiv', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




@_coconut_tco  #292 (line in Coconut source)
def _coconut_op_U3c_U5c_U3e(a: Matrix[T.Any], b: T.Any) -> T.Any:  #292 (line in Coconut source)
    """
    (<\\>) :: (LSDiv c, Field t) => Matrix t -> c t -> c t
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(lSDiv)(a, b)  #296 (line in Coconut source)


# What an LU decomposition is good for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U5c_U3e)  #292 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def inv(m: Matrix[T.Any]) -> Matrix[T.Any]:  #302 (line in Coconut source)
    """
    inv :: Field t => Matrix t -> Matrix t
    """  #305 (line in Coconut source)
    _coconut_case_match_to_0 = linearSolve(_square("inv", m), _identity_like(m))  #306 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #307 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #307 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #307 (line in Coconut source)
        x = _coconut.unmatched  #307 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #307 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #307 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #307 (line in Coconut source)
            _coconut_case_match_check_0 = True  #307 (line in Coconut source)
    if _coconut_case_match_check_0:  #307 (line in Coconut source)
        x = _coconut_match_set_name_x  #307 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #307 (line in Coconut source)
        return x  #307 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #308 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #308 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #308 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #308 (line in Coconut source)
                _coconut_case_match_check_0 = True  #308 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #308 (line in Coconut source)
            return _coconut_tail_call_of(error)("inv: the matrix is singular")  #308 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #306 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #306 (line in Coconut source)
                _coconut.match_already_handled()  #306 (line in Coconut source)
            else:  #306 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #306 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #306 (line in Coconut source)

    raise _coconut_MatchError('match linearSolve(_square("inv", m), _identity_like(m)):', _coconut_case_match_to_0)  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inv)  #302 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _identity_like(m: Matrix[T.Any]) -> Matrix[T.Any]:  #311 (line in Coconut source)
    """The identity, of m's size and with its kind of elements."""  #312 (line in Coconut source)
    one = one_like(flatten_(_dividing(m)))  #313 (line in Coconut source)
    return _coconut_tail_call_of(diagRect)(one - one, Vector([one,] * rows(m)), rows(m), rows(m))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity_like)  #311 (line in Coconut source)


def _sign(swaps: _coconut.typing.Sequence[int]) -> int:  #317 (line in Coconut source)
    """Whether the rows were swapped an even number of times."""  #318 (line in Coconut source)
    return (-1)**sum((i != p for i, p in enumerate(swaps)))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sign)  #317 (line in Coconut source)


def det(m: Matrix[T.Any]) -> T.Any:  #322 (line in Coconut source)
    """
    det :: Field t => Matrix t -> t
    """  #325 (line in Coconut source)
    _coconut_where_factors_0, _coconut_where_swaps_2 = luPacked(_square("det", m))  #327 (line in Coconut source)


    return reduce((_coconut.operator.mul), takeDiag(_coconut_where_factors_0), _sign(_coconut_where_swaps_2))  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(det)  #322 (line in Coconut source)


def invlndet(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]):  #330 (line in Coconut source)
    """
    invlndet :: Field t => Matrix t -> (Matrix t, (t, t))
    -- the inverse, and the logarithm of the determinant's magnitude, with its sign
    """  #334 (line in Coconut source)
    lup = luPacked(_square("invlndet", m))  #335 (line in Coconut source)
    d = takeDiag(lup.factors)  #336 (line in Coconut source)
    return (  #337 (line in Coconut source)
        luSolve(lup, _identity_like(m)), (  #338 (line in Coconut source)
            sum((math.log(abs(x)) for x in d)),  #340 (line in Coconut source)
            reduce((_coconut.operator.mul), [x / abs(x) for x in d], _sign(lup.swaps))))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invlndet)  #330 (line in Coconut source)


def luFact(  #346 (line in Coconut source)
    packed: LU[T.Any]) -> (  #347 (line in Coconut source)
    _coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any], Matrix[T.Any], T.Any]):  #348 (line in Coconut source)
    """
    luFact :: Numeric t => LU t -> (Matrix t, Matrix t, Matrix t, t)
    """  #351 (line in Coconut source)
    factors, swaps = packed  #352 (line in Coconut source)
    r, c = rows(factors), cols(factors)  #353 (line in Coconut source)
    k = min(r, c)  #354 (line in Coconut source)
    one = one_like(flatten_(factors))  #355 (line in Coconut source)
    zero = one - one  #356 (line in Coconut source)
    lower = [[  #357 (line in Coconut source)
            one if i == j else factors.elements[i][j] if j < i else zero  #359 (line in Coconut source)
            for j in range(k)]  #360 (line in Coconut source)
        for i in range(r)]  #362 (line in Coconut source)
    upper = [  #364 (line in Coconut source)
        [factors.elements[i][j] if j >= i else zero for j in range(c)] for i in range(k)]  #365 (line in Coconut source)
    # (swapping the identity's rows gives what undoes them)
    undo = _D.permuted(swaps, _identity_like(Matrix(((one,),) * r, 1)).elements)  #368 (line in Coconut source)
    return (  #369 (line in Coconut source)
        _made(lower, k),  #370 (line in Coconut source)
        _made(upper, c),  #371 (line in Coconut source)
        _made(_D.transposed(undo), r),  #372 (line in Coconut source)
        _sign(swaps))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(luFact)  #346 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def lu(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any], Matrix[T.Any], T.Any]):  #377 (line in Coconut source)
    """
    lu :: Field t => Matrix t -> (Matrix t, Matrix t, Matrix t, t)
    -- (l, u, p, s), where m is p <> l <> u, for a permutation p whose determinant is s
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(luFact)(luPacked(m))  #382 (line in Coconut source)


# Cholesky:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lu)  #377 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def mbChol(h: Herm[T.Any]) -> Maybe[Matrix[T.Any]]:  #388 (line in Coconut source)
    """
    mbChol :: Field t => Herm t -> Maybe (Matrix t)
    -- chol, if the matrix is positive definite
    """  #392 (line in Coconut source)
    found = _D.cholesky(_floating(h.unSym).elements)  #393 (line in Coconut source)
    if found is None:  #394 (line in Coconut source)
        return nothing  #394 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_made(found, cols(h.unSym)))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mbChol)  #388 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def chol(h: Herm[T.Any]) -> Matrix[T.Any]:  #397 (line in Coconut source)
    """
    chol :: Field t => Herm t -> Matrix t
    -- the upper triangular c, where h is tr(c) <> c
    """  #401 (line in Coconut source)
    _coconut_case_match_to_1 = mbChol(h)  #402 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #403 (line in Coconut source)
    if TYPE_CHECKING:  #403 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #403 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #403 (line in Coconut source)
        c = _coconut.unmatched  #403 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #403 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #403 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_14[0]  #403 (line in Coconut source)
            _coconut_case_match_check_1 = True  #403 (line in Coconut source)
    if _coconut_case_match_check_1:  #403 (line in Coconut source)
        c = _coconut_match_set_name_c  #403 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #403 (line in Coconut source)
        return c  #403 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #404 (line in Coconut source)
        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #404 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #404 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #404 (line in Coconut source)
                _coconut_case_match_check_1 = True  #404 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #404 (line in Coconut source)
            return _coconut_tail_call_of(error)("chol: the matrix isn't positive definite")  #404 (line in Coconut source)


    # QR:


    if _coconut_case_match_check_1 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #402 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #402 (line in Coconut source)
                _coconut.match_already_handled()  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #402 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #402 (line in Coconut source)

    raise _coconut_MatchError('match mbChol(h):', _coconut_case_match_to_1)  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(chol)  #397 (line in Coconut source)


def qrRaw(m: Matrix[T.Any]) -> QR[T.Any]:  #410 (line in Coconut source)
    """
    qrRaw :: Field t => Matrix t -> QR t
    """  #413 (line in Coconut source)
    _coconut_where_packed_0, _coconut_where_taus_0 = _D.packed_qr(_floating(m).elements)  #415 (line in Coconut source)


    return QR(_made(_coconut_where_packed_0, cols(m)), Vector(_coconut_where_taus_0))  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(qrRaw)  #410 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def qrgr(k: int, packed: QR[T.Any]) -> Matrix[T.Any]:  #418 (line in Coconut source)
    """
    qrgr :: Field t => Int -> QR t -> Matrix t
    -- the first k columns of q
    """  #422 (line in Coconut source)
    if 0 <= k <= len(packed.taus):  #431 (line in Coconut source)
        return _coconut_tail_call_of(_made)(  #424 (line in Coconut source)
                _D.by_q(  #425 (line in Coconut source)
                    _D.unpacked_steps(packed.factors.elements, packed.taus),  #426 (line in Coconut source)
                    _D.identity(rows(packed.factors), k)), k)  #427 (line in Coconut source)
    return _coconut_tail_call_of(error)("qrgr expects k <= min(rows,cols)")  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qrgr)  #418 (line in Coconut source)


def qr(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any]]):  #436 (line in Coconut source)
    """
    qr :: Field t => Matrix t -> (Matrix t, Matrix t)
    -- (q, r), where m is q <> r, q is unitary, and r is upper triangular
    """  #440 (line in Coconut source)
    r, steps = _D.qr(_floating(m).elements)  #441 (line in Coconut source)
    return (  #442 (line in Coconut source)
        _made(_D.by_q(steps, _D.identity(rows(m))), rows(m)),  #443 (line in Coconut source)
        _made(_D.full_r(r, rows(m), cols(m)), cols(m)))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qr)  #436 (line in Coconut source)


def thinQR(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any]]):  #448 (line in Coconut source)
    """
    thinQR :: Field t => Matrix t -> (Matrix t, Matrix t)
    -- qr, without the columns of q and the rows of r that don't matter
    """  #452 (line in Coconut source)
    k = min(rows(m), cols(m))  #453 (line in Coconut source)
    r, steps = _D.qr(_floating(m).elements)  #454 (line in Coconut source)
    return (  #455 (line in Coconut source)
        _made(_D.by_q(steps, _D.identity(rows(m), k)), k),  #456 (line in Coconut source)
        _made(_D.full_r(r, k, cols(m)), cols(m)))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thinQR)  #448 (line in Coconut source)


def _rq(func: T.Any, m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any]]):  #461 (line in Coconut source)
    """An RQ decomposition, from the QR one of the matrix turned around."""  #462 (line in Coconut source)
    q, r = func(tr(flipud(fliprl(m))))  #463 (line in Coconut source)
    return (fliprl(flipud(tr(r))), fliprl(flipud(tr(q))))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rq)  #461 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def rq(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any]]):  #467 (line in Coconut source)
    """
    rq :: Field t => Matrix t -> (Matrix t, Matrix t)
    -- (r, q), where m is r <> q, q is unitary, and r is upper triangular
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(_rq)(qr, m)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rq)  #467 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def thinRQ(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any]]):  #475 (line in Coconut source)
    """
    thinRQ :: Field t => Matrix t -> (Matrix t, Matrix t)
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of(_rq)(thinQR, m)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thinRQ)  #475 (line in Coconut source)


def haussholder(tau: T.Any, v: Vector[T.Any]) -> Matrix[T.Any]:  #482 (line in Coconut source)
    """
    haussholder :: Field a => a -> Vector a -> Matrix a
    -- the identity less tau of v's outer product with its conjugate
    """  #486 (line in Coconut source)
    return ident_(len(v)) - outer(v, cmap(((lambda _coconut_obj: _coconut_obj.conjugate()) if TYPE_CHECKING else _coconut.operator.methodcaller("conjugate")), v)) * tau  #487 (line in Coconut source)


# Hessenberg and Schur:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(haussholder)  #482 (line in Coconut source)


def hess(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any]]):  #493 (line in Coconut source)
    """
    hess :: Field t => Matrix t -> (Matrix t, Matrix t)
    -- (p, h), where m is p <> h <> tr(p), p is unitary, and h has zeros below the elements under
    --  its diagonal
    """  #498 (line in Coconut source)
    p, h = _D.hessenberg(_floating(_square("hess", m)).elements)  #499 (line in Coconut source)
    return (_made(p, cols(m)), _made(h, cols(m)))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hess)  #493 (line in Coconut source)


def schur(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Matrix[T.Any]]):  #503 (line in Coconut source)
    """
    schur :: Field t => Matrix t -> (Matrix t, Matrix t)
    -- (u, s), where m is u <> s <> tr(u), u is unitary, and s is upper triangular, but for blocks
    --  of two rows on a real matrix's diagonal
    """  #508 (line in Coconut source)
    u, s = _D.schur(_floating(_square("schur", m)).elements)  #509 (line in Coconut source)
    return (_made(u, cols(m)), _made(s, cols(m)))  #510 (line in Coconut source)


# Singular values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schur)  #503 (line in Coconut source)


def _wide(m: Matrix[T.Any]) -> bool:  #516 (line in Coconut source)
    return rows(m) < cols(m)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wide)  #516 (line in Coconut source)


def thinSVD(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Vector[float], Matrix[T.Any]]):  #519 (line in Coconut source)
    """
    thinSVD :: Field t => Matrix t -> (Matrix t, Vector Double, Matrix t)
    -- (u, s, v), where m is u <> diag(s) <> tr(v), with min(rows(m), cols(m)) singular values
    """  #523 (line in Coconut source)
    if _wide(m):  #524 (line in Coconut source)
        v, s, u = thinSVD(tr(m))  #525 (line in Coconut source)
        return (u, s, v)  #526 (line in Coconut source)
    us, values, vs = _D.svd(_floating(m).elements)  #527 (line in Coconut source)
    return (_from_vectors(us, rows(m)), Vector(values), _from_vectors(vs, cols(m)))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thinSVD)  #519 (line in Coconut source)


def svd(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Vector[float], Matrix[T.Any]]):  #531 (line in Coconut source)
    """
    svd :: Field t => Matrix t -> (Matrix t, Vector Double, Matrix t)
    -- (u, s, v), where m is u <> diagRect(0, s, rows(m), cols(m)) <> tr(v), and both u and v are
    --  unitary
    """  #536 (line in Coconut source)
    if _wide(m):  #537 (line in Coconut source)
        v, s, u = svd(tr(m))  #538 (line in Coconut source)
        return (u, s, v)  #539 (line in Coconut source)
    us, values, vs = _D.svd(_floating(m).elements)  #540 (line in Coconut source)
    return (  #541 (line in Coconut source)
        _from_vectors(_D.completed(us, rows(m)), rows(m)),  #542 (line in Coconut source)
        Vector(values),  #543 (line in Coconut source)
        _from_vectors(vs, cols(m)))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(svd)  #531 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def singularValues(m: Matrix[T.Any]) -> Vector[float]:  #548 (line in Coconut source)
    """
    singularValues :: Field t => Matrix t -> Vector Double
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(Vector)(  #552 (line in Coconut source)
        _D.svd(_floating(tr(m) if _wide(m) else m).elements, False)[1])  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singularValues)  #548 (line in Coconut source)


def compactSVDTol(  #557 (line in Coconut source)
    r: float,  #558 (line in Coconut source)
    m: Matrix[T.Any]) -> (  #559 (line in Coconut source)
    _coconut.typing.Tuple[Matrix[T.Any], Vector[float], Matrix[T.Any]]):  #560 (line in Coconut source)
    """
    compactSVDTol :: Field t => Double -> Matrix t -> (Matrix t, Vector Double, Matrix t)
    -- compactSVD, where the singular values that are r * eps * max(rows(m), cols(m)) of the
    --  greatest one or less are seen as zeros
    """  #565 (line in Coconut source)
    u, s, v = thinSVD(m)  #566 (line in Coconut source)
    d = max(1, rankSVD(r * eps, m, s))  #567 (line in Coconut source)
    return (takeColumns(d, u), Vector(tuple(s)[:d]), takeColumns(d, v))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compactSVDTol)  #557 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def compactSVD(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Vector[float], Matrix[T.Any]]):  #571 (line in Coconut source)
    """
    compactSVD :: Field t => Matrix t -> (Matrix t, Vector Double, Matrix t)
    -- thinSVD, without the singular values that are zero, unless all of them are
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(compactSVDTol)(1, m)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compactSVD)  #571 (line in Coconut source)


def rightSV(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Vector[float], Matrix[T.Any]]):  #579 (line in Coconut source)
    """
    rightSV :: Field t => Matrix t -> (Vector Double, Matrix t)
    -- the singular values, and all of the right singular vectors, as columns
    """  #583 (line in Coconut source)
    _, s, v = svd(m) if _wide(m) else thinSVD(m)  #584 (line in Coconut source)
    return (s, v)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rightSV)  #579 (line in Coconut source)


def leftSV(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Matrix[T.Any], Vector[float]]):  #588 (line in Coconut source)
    """
    leftSV :: Field t => Matrix t -> (Matrix t, Vector Double)
    """  #591 (line in Coconut source)
    u, s, _ = thinSVD(m) if _wide(m) else svd(m)  #592 (line in Coconut source)
    return (u, s)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftSV)  #588 (line in Coconut source)


def ranksv(teps: float, maxdim: int, s: _coconut.typing.Sequence[float]) -> int:  #596 (line in Coconut source)
    """
    ranksv :: Double -> Int -> [Double] -> Int
    -- a matrix's rank, from a tolerance, the greater of its sizes, and its singular values
    """  #600 (line in Coconut source)
    greatest = max(s, default=0.0)  #601 (line in Coconut source)
    return sum((x > maxdim * greatest * teps for x in s)) if greatest > teps else 0  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ranksv)  #596 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def rankSVD(teps: float, m: Matrix[T.Any], s: _coconut.typing.Sequence[float]) -> int:  #605 (line in Coconut source)
    """
    rankSVD :: Element t => Double -> Matrix t -> Vector Double -> Int
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of(ranksv)(teps, max(rows(m), cols(m)), s)  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rankSVD)  #605 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def rank(m: Matrix[T.Any]) -> int:  #612 (line in Coconut source)
    """
    rank :: Field t => Matrix t -> Int
    """  #615 (line in Coconut source)
    return _coconut_tail_call_of(rankSVD)(eps, m, singularValues(m))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rank)  #612 (line in Coconut source)


def rcond(m: Matrix[T.Any]) -> float:  #619 (line in Coconut source)
    """
    rcond :: Field t => Matrix t -> Double
    -- the least singular value by the greatest one
    """  #623 (line in Coconut source)
    _coconut_where_s_0 = singularValues(m)  #625 (line in Coconut source)


    return _coconut_where_s_0[-1] / _coconut_where_s_0[0] if _coconut_where_s_0[0] else 0.0  #624 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rcond)  #619 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def pinvTol(t: float, m: Matrix[T.Any]) -> Matrix[T.Any]:  #628 (line in Coconut source)
    """
    pinvTol :: Field t => Double -> Matrix t -> Matrix t
    -- pinv, with another tolerance, which is multiplied by eps
    """  #632 (line in Coconut source)
    u, s, v = thinSVD(m)  #633 (line in Coconut source)
    tol = max(rows(m), cols(m)) * s[0] * t * eps  #634 (line in Coconut source)
    return _coconut_tail_call_of(mXm)(v * asRowOf([1 / x if x > tol else 0.0 for x in s]), tr(u))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pinvTol)  #628 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def asRowOf(xs: _coconut.typing.Sequence[float]) -> Matrix[float]:  #638 (line in Coconut source)
    """A matrix with one row, which multiplies each column of another."""  #639 (line in Coconut source)
    return _coconut_tail_call_of(Matrix)((tuple(xs),), len(xs))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRowOf)  #638 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def pinv(m: Matrix[T.Any]) -> Matrix[T.Any]:  #643 (line in Coconut source)
    """
    pinv :: Field t => Matrix t -> Matrix t
    -- the pseudoinverse
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(pinvTol)(1, m)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pinv)  #643 (line in Coconut source)


if TYPE_CHECKING:  #651 (line in Coconut source)
    @_coconut_tco  #651 (line in Coconut source)
    def _known_rank(hint: Either[float, int], m: Matrix[T.Any], s: _coconut.typing.Sequence[float]) -> int:  #651 (line in Coconut source)
        """A rank, from a tolerance or itself."""  #651 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #651 (line in Coconut source)
            if _coconut.isinstance(hint, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(hint, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #651 (line in Coconut source)
                pass  #651 (line in Coconut source)
            else:  #651 (line in Coconut source)
                _coconut.match_must_be_total(hint)  #651 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #654 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #655 (line in Coconut source)
        if _coconut.isinstance(hint, Left):  #654 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(Left)(hint))[0]  #654 (line in Coconut source)
            return rankSVD(t, m, s)  #654 (line in Coconut source)
        if _coconut.isinstance(hint, Right):  #655 (line in Coconut source)
            k = _coconut.data_fields_tuple(_coconut.fields_of(Right)(hint))[0]  #655 (line in Coconut source)
            return k  #655 (line in Coconut source)


        raise _coconut.NotImplementedError  #651 (line in Coconut source)
else:  #651 (line in Coconut source)
    @_coconut_tco  #651 (line in Coconut source)
    @_coconut_match_params('1 hint, m, s', {"hint": 'Either[float, int]', "m": 'Matrix[T.Any]', "s": '_coconut.typing.Sequence[float]', "return": 'int'})  #651 (line in Coconut source)
    def _known_rank(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #651 (line in Coconut source)
        """A rank, from a tolerance or itself."""  #651 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #651 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #651 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #651 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #651 (line in Coconut source)
        if not _coconut_match_check_2:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #654 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #654 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #654 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #654 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #654 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #654 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #654 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_17  #654 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_18  #654 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #654 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_19[0]  #654 (line in Coconut source)
                        if not _coconut_match_kwargs:  #654 (line in Coconut source)
                            _coconut_match_check_2 = True  #654 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #654 (line in Coconut source)
                        _coconut_match_check_2 = None  #654 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, Left, 'Left', 1, ())  #654 (line in Coconut source)
            if _coconut_match_check_2:  #654 (line in Coconut source)
                t = _coconut_match_set_name_t  #654 (line in Coconut source)
                m = _coconut_match_set_name_m  #654 (line in Coconut source)
                s = _coconut_match_set_name_s  #654 (line in Coconut source)

                return _coconut_tail_call_of(rankSVD)(t, m, s)  #654 (line in Coconut source)

        if not _coconut_match_check_2:  #655 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #655 (line in Coconut source)
            if _coconut_match_args_len == 3:  #655 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #655 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #655 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Right, 'Right', 1)  # type: _coconut_matched_fields  #655 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #655 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_21[0]  #655 (line in Coconut source)
                        if not _coconut_match_kwargs:  #655 (line in Coconut source)
                            _coconut_match_check_2 = True  #655 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #655 (line in Coconut source)
                        _coconut_match_check_2 = None  #655 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, Right, 'Right', 1, ())  #655 (line in Coconut source)
            if _coconut_match_check_2:  #655 (line in Coconut source)
                k = _coconut_match_set_name_k  #655 (line in Coconut source)

                return k  #655 (line in Coconut source)



        if not _coconut_match_check_2:  #651 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _known_rank', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #651 (line in Coconut source)




@_coconut_tco  #658 (line in Coconut source)
def nullspaceSVD(  #658 (line in Coconut source)
    hint: Either[float, int],  #659 (line in Coconut source)
    m: Matrix[T.Any],  #660 (line in Coconut source)
    sv: (_coconut.typing.Tuple[Vector[float], Matrix[T.Any]])  #661 (line in Coconut source)
    ) -> Matrix[T.Any]:  #662 (line in Coconut source)
    """
    nullspaceSVD :: Field t
        => Either Double Int -> Matrix t -> (Vector Double, Matrix t) -> Matrix t
    -- m's nullspace, from a tolerance or m's rank, and rightSV(m)
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(dropColumns)(_known_rank(hint, m, sv[0]), sv[1])  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullspaceSVD)  #658 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def nullspace(m: Matrix[T.Any]) -> Matrix[T.Any]:  #671 (line in Coconut source)
    """
    nullspace :: Field t => Matrix t -> Matrix t
    -- an orthonormal basis of the vectors that m makes zero, as columns
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(nullspaceSVD)(Left(eps), m, rightSV(m))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullspace)  #671 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def orthSVD(  #679 (line in Coconut source)
    hint: Either[float, int],  #680 (line in Coconut source)
    m: Matrix[T.Any],  #681 (line in Coconut source)
    sv: (_coconut.typing.Tuple[Matrix[T.Any], Vector[float]])  #682 (line in Coconut source)
    ) -> Matrix[T.Any]:  #683 (line in Coconut source)
    """
    orthSVD :: Field t
        => Either Double Int -> Matrix t -> (Matrix t, Vector Double) -> Matrix t
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(takeColumns)(_known_rank(hint, m, sv[1]), sv[0])  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orthSVD)  #679 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def orth(m: Matrix[T.Any]) -> Matrix[T.Any]:  #691 (line in Coconut source)
    """
    orth :: Field t => Matrix t -> Matrix t
    -- an orthonormal basis of what m can give, as columns
    """  #695 (line in Coconut source)
    return _coconut_tail_call_of(orthSVD)(Left(eps), m, leftSV(m))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orth)  #691 (line in Coconut source)


def null1(m: Matrix[float]) -> Vector[float]:  #699 (line in Coconut source)
    """
    null1 :: Matrix R -> Vector R
    -- the vector that m makes the least of
    """  #703 (line in Coconut source)
    return toColumns(rightSV(m)[1])[-1]  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null1)  #699 (line in Coconut source)


def null1sym(h: Herm[float]) -> Vector[float]:  #707 (line in Coconut source)
    """
    null1sym :: Herm R -> Vector R
    """  #710 (line in Coconut source)
    return toColumns(eigSH(h)[1])[-1]  #711 (line in Coconut source)


# Eigenvalues:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null1sym)  #707 (line in Coconut source)


def eig(m: Matrix[T.Any]) -> (_coconut.typing.Tuple[Vector[complex], Matrix[complex]]):  #717 (line in Coconut source)
    """
    eig :: Field t => Matrix t -> (Vector (Complex Double), Matrix (Complex Double))
    -- (s, v), where m <> v is v <> diag(s)
    """  #721 (line in Coconut source)
    values, vectors = _D.eigen(_floating(_square("eig", m)).elements)  #722 (line in Coconut source)
    return (Vector(values), complex_(_from_vectors(vectors, rows(m))))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eig)  #717 (line in Coconut source)


@_coconut_tco  #726 (line in Coconut source)
def eigenvalues(m: Matrix[T.Any]) -> Vector[complex]:  #726 (line in Coconut source)
    """
    eigenvalues :: Field t => Matrix t -> Vector (Complex Double)
    """  #729 (line in Coconut source)
    return _coconut_tail_call_of(Vector)(  #730 (line in Coconut source)
        _D.eigenvalues_of(  #731 (line in Coconut source)
            _D.schur(_floating(_square("eigenvalues", m)).elements, False)[1]))  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eigenvalues)  #726 (line in Coconut source)


def eigSH(h: Herm[T.Any]) -> (_coconut.typing.Tuple[Vector[float], Matrix[T.Any]]):  #737 (line in Coconut source)
    """
    eigSH :: Field t => Herm t -> (Vector Double, Matrix t)
    -- (s, v), where h is v <> diag(s) <> tr(v), and s goes from the greatest to the least
    """  #741 (line in Coconut source)
    values, vectors = _D.hermitian_eigen(_floating(h.unSym).elements)  #742 (line in Coconut source)
    return (Vector(values), _from_vectors(vectors, rows(h.unSym)))  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eigSH)  #737 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def eigenvaluesSH(h: Herm[T.Any]) -> Vector[float]:  #746 (line in Coconut source)
    """
    eigenvaluesSH :: Field t => Herm t -> Vector Double
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(Vector)(_D.hermitian_eigen(_floating(h.unSym).elements, False)[0])  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eigenvaluesSH)  #746 (line in Coconut source)


def geigSH(a: Herm[T.Any], b: Herm[T.Any]) -> (_coconut.typing.Tuple[Vector[float], Matrix[T.Any]]):  #753 (line in Coconut source)
    """
    geigSH :: Field t => Herm t -> Herm t -> (Vector Double, Matrix t)
    -- (s, v), where a <> v is b <> v <> diag(s), for a positive definite b
    """  #757 (line in Coconut source)
    iu = inv(chol(b))  #758 (line in Coconut source)
    s, v = eigSH(trustSym(mXm(mXm(tr(iu), a.unSym), iu)))  #759 (line in Coconut source)
    return (s, mXm(iu, v))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geigSH)  #753 (line in Coconut source)


def _turned_pencil(  #763 (line in Coconut source)
    a: Matrix[T.Any],  #764 (line in Coconut source)
    b: Matrix[T.Any]) -> (  #765 (line in Coconut source)
    _coconut.typing.Tuple[float, float, Matrix[T.Any]]):  #766 (line in Coconut source)
    """
    A cosine c, a sine s, and m, whose eigenvalues t stand for (s + t c) / (c - t s).

    Instead of a v = k b v, this solves (c a - s b) v = t (c b + s a) v, by an angle where
    c b + s a can be inverted, even if b can't be.
    """  #772 (line in Coconut source)
    _coconut_where_angles_0 = [(1.0, 0.0), (0.0, 1.0), (0.8, 0.6), (0.6, -0.8), (0.96, -0.28)]  #774 (line in Coconut source)
    _coconut_where_conditions_0 = [rcond(b * c + a * s) for c, s in _coconut_where_angles_0]  #775 (line in Coconut source)
    _coconut_where_good_0 = [i for i, x in enumerate(_coconut_where_conditions_0) if x > 1e-4]  #776 (line in Coconut source)
    _coconut_where_c_0, _coconut_where_s_1 = _coconut_where_angles_0[_coconut_where_good_0[0] if _coconut_where_good_0 else _coconut_where_conditions_0.index(max(_coconut_where_conditions_0))]  #777 (line in Coconut source)


    return (_coconut_where_c_0, _coconut_where_s_1, luSolve(luPacked(b * _coconut_where_c_0 + a * _coconut_where_s_1), a * _coconut_where_c_0 - b * _coconut_where_s_1))  #773 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turned_pencil)  #763 (line in Coconut source)


def geig(  #780 (line in Coconut source)
    a: Matrix[T.Any],  #781 (line in Coconut source)
    b: Matrix[T.Any]) -> (  #782 (line in Coconut source)
    _coconut.typing.Tuple[Vector[complex], Vector[T.Any], Matrix[complex]]):  #783 (line in Coconut source)
    """
    geig :: Field t
        => Matrix t -> Matrix t -> (Vector (Complex Double), Vector t, Matrix (Complex Double))
    -- (alphas, betas, v), where a <> v is b <> v <> diag(alphas / betas), and a beta can be 0
    """  #788 (line in Coconut source)
    c, s, m = _turned_pencil(_floating(a), _floating(b))  #789 (line in Coconut source)
    values, v = eig(m)  #790 (line in Coconut source)
    small = 100 * rows(a) * eps  #791 (line in Coconut source)
    pairs = [(s + t * c, c - t * s) for t in values]  #792 (line in Coconut source)
    # (each pair is turned so that beta is real, and not negative)
    alphas = Vector(  #794 (line in Coconut source)
        (alpha * beta.conjugate() / abs(beta) if abs(beta) > small else alpha  #795 (line in Coconut source)
        for alpha, beta in pairs))  #796 (line in Coconut source)
    betas = Vector((abs(beta) if abs(beta) > small else 0.0 for _, beta in pairs))  #798 (line in Coconut source)
    return (alphas, betas, v)  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geig)  #780 (line in Coconut source)


def geigenvalues(  #802 (line in Coconut source)
    a: Matrix[T.Any],  #803 (line in Coconut source)
    b: Matrix[T.Any]) -> (  #804 (line in Coconut source)
    _coconut.typing.Tuple[Vector[complex], Vector[T.Any]]):  #805 (line in Coconut source)
    """
    geigenvalues :: Field t => Matrix t -> Matrix t -> (Vector (Complex Double), Vector t)
    """  #808 (line in Coconut source)
    return geig(a, b)[:2]  #809 (line in Coconut source)


# Norms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(geigenvalues)  #802 (line in Coconut source)


def _magnitudes(x: T.Any) -> _coconut.typing.Sequence[_coconut.typing.Sequence[float]]:  #815 (line in Coconut source)
    """The magnitudes of a matrix's elements, or a vector's, as a column."""  #816 (line in Coconut source)
    return (  #817 (line in Coconut source)
        [[float(abs(y)) for y in xs] for xs in x.elements]  #818 (line in Coconut source)
        if (isinstance)(x, Matrix)  #819 (line in Coconut source)
        else [[float(abs(y)),] for y in x])  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_magnitudes)  #815 (line in Coconut source)


def norm_0(x: T.Any) -> float:  #824 (line in Coconut source)
    """
    norm_0 :: Normed a => a -> R
    -- how many elements aren't zero, or as good as zero beside the greatest one
    """  #828 (line in Coconut source)
    found = [*flatten(_magnitudes(x)),]  #829 (line in Coconut source)
    return float(sum((y > eps * max(found) for y in found)))  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_0)  #824 (line in Coconut source)


def norm_1(x: T.Any) -> float:  #833 (line in Coconut source)
    """
    norm_1 :: Normed a => a -> R
    -- the sum of a vector's magnitudes, or the greatest one of a matrix's columns
    """  #837 (line in Coconut source)
    return float(max(_coconut.map(sum, zip(*_magnitudes(x))), default=0.0))  #838 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_1)  #833 (line in Coconut source)


@_coconut_tco  #841 (line in Coconut source)
def norm_2(x: T.Any) -> float:  #841 (line in Coconut source)
    """
    norm_2 :: Normed a => a -> R
    -- a vector's length, or a matrix's greatest singular value
    """  #845 (line in Coconut source)
    if (isinstance)(x, Matrix):  #846 (line in Coconut source)
        return singularValues(x)[0]  #846 (line in Coconut source)
    return _coconut_tail_call_of(_D.norm)(x)  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_2)  #841 (line in Coconut source)


def norm_Inf(x: T.Any) -> float:  #849 (line in Coconut source)
    """
    norm_Inf :: Normed a => a -> R
    -- a vector's greatest magnitude, or the greatest sum of one of a matrix's rows
    """  #853 (line in Coconut source)
    return (  #854 (line in Coconut source)
        (float)(  #859 (line in Coconut source)
        (max)(  #858 (line in Coconut source)
        (_coconut.map)(sum,  #857 (line in Coconut source)
        (_magnitudes)(x)),  #856 (line in Coconut source)
        default=0.0)))  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_Inf)  #849 (line in Coconut source)


@_coconut_tco  #863 (line in Coconut source)
def norm_Frob(m: Matrix[T.Any]) -> float:  #863 (line in Coconut source)
    """
    norm_Frob :: (Normed (Vector t), Element t) => Matrix t -> R
    -- a matrix's length, as if it were a vector
    """  #867 (line in Coconut source)
    return _coconut_tail_call_of(_D.norm)(flatten_(m))  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_Frob)  #863 (line in Coconut source)


def norm_nuclear(m: Matrix[T.Any]) -> float:  #871 (line in Coconut source)
    """
    norm_nuclear :: Field t => Matrix t -> R
    -- the sum of the singular values
    """  #875 (line in Coconut source)
    return sum(singularValues(m))  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm_nuclear)  #871 (line in Coconut source)


def magnit(e: float, x: T.Any) -> bool:  #879 (line in Coconut source)
    """
    magnit :: (Element t, Normed (Vector t)) => R -> t -> Bool
    -- whether x's magnitude is greater than e
    """  #883 (line in Coconut source)
    return abs(x) > e  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(magnit)  #879 (line in Coconut source)


def normalize(v: Vector[T.Any]) -> Vector[T.Any]:  #887 (line in Coconut source)
    """
    normalize :: (Normed (Vector t), Num (Vector t), Field t) => Vector t -> Vector t
    """  #890 (line in Coconut source)
    return v / norm_2(v)  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #887 (line in Coconut source)


def relativeError(norm: _coconut.typing.Callable[[T.Any], float], a: T.Any, b: T.Any) -> float:  #894 (line in Coconut source)
    """
    relativeError :: Num a => (a -> Double) -> a -> a -> Double
    """  #897 (line in Coconut source)
    sizes = [norm(a), norm(b)]  #898 (line in Coconut source)
    return max(sizes) if min(sizes) < peps else norm(a - b) / max(sizes)  #899 (line in Coconut source)


# Functions of matrices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relativeError)  #894 (line in Coconut source)


def expm(m: Matrix[T.Any]) -> Matrix[T.Any]:  #905 (line in Coconut source)
    """
    expm :: Field t => Matrix t -> Matrix t
    -- the matrix exponential, from a Padé approximation (Golub and Van Loan's algorithm 11.3.1)
    """  #909 (line in Coconut source)
    found = _floating(_square("expm", m))  #910 (line in Coconut source)
    size = norm_Inf(found)  #911 (line in Coconut source)
    j = max(0, math.floor(math.log2(size))) if size else 0  #912 (line in Coconut source)
    a = found / 2.0**j  #913 (line in Coconut source)
    q = 7  #914 (line in Coconut source)
    one = _identity_like(found)  #915 (line in Coconut source)

    def step(state: T.Any, k: int) -> T.Any:  #917 (line in Coconut source)
        c, x, n, d = state  #918 (line in Coconut source)
        c1 = c * (q - k + 1) / ((2 * q - k + 1) * k)  #919 (line in Coconut source)
        x1 = mXm(a, x)  #920 (line in Coconut source)
        return (c1, x1, n + x1 * c1, d + x1 * ((-1)**k * c1))  #921 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "int": lambda: int})  #917 (line in Coconut source)


    _, _, n, d = reduce(step, range(1, q + 1), (1.0, one, one, one))  #923 (line in Coconut source)
    return reduce(lambda x, _i: mXm(x, x), range(j), luSolve(luPacked(d), n))  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expm)  #905 (line in Coconut source)


@_coconut_tco  #927 (line in Coconut source)
def sqrtm(m: Matrix[T.Any]) -> Matrix[T.Any]:  #927 (line in Coconut source)
    """
    sqrtm :: Field t => Matrix t -> Matrix t
    -- a matrix's square root, for invertible matrices that have a real one; for others, there's
    --  matFunc(sqrt, m)
    """  #932 (line in Coconut source)
    @_coconut_tco  #933 (line in Coconut source)
    def _coconut_where_go_0(y: Matrix[T.Any], z: Matrix[T.Any], tries: int) -> Matrix[T.Any]:  #934 (line in Coconut source)
        while True:  #934 (line in Coconut source)
            y1 = (y + inv(z)) * 0.5  #935 (line in Coconut source)
            if norm_1(y1 - y) < max(1.0, norm_1(y)) * 4 * peps:  #936 (line in Coconut source)
                return y1  #937 (line in Coconut source)
            if tries > 100:  #938 (line in Coconut source)
                raise ValueError("sqrtm: no square root was found")  #939 (line in Coconut source)
            try:  #940 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_where_go_0 is _coconut_recursive_func_0  #940 (line in Coconut source)
            except _coconut.NameError:  #940 (line in Coconut source)
                _coconut_tre_check_0 = False  #940 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #940 (line in Coconut source)
                (y, z, tries,) = (y1, (inv(y) + z) * 0.5, tries + 1,)  #940 (line in Coconut source)
                continue  #940 (line in Coconut source)
            else:  #940 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_go_0)(y1, (inv(y) + z) * 0.5, tries + 1)  #940 (line in Coconut source)
            return None  #934 (line in Coconut source)


    _coconut_recursive_func_0 = _coconut_where_go_0  #934 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"Matrix": lambda: Matrix, "T": lambda: T, "int": lambda: int})  #934 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(_floating(_square("sqrtm", m)), _identity_like(m), 0)  #933 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqrtm)  #927 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def matFunc(func: _coconut.typing.Callable[[complex], T.Any], m: Matrix[T.Any]) -> Matrix[complex]:  #943 (line in Coconut source)
    """
    matFunc :: (Complex Double -> Complex Double)
        -> Matrix (Complex Double) -> Matrix (Complex Double)
    -- a function of a diagonalizable matrix, such as matFunc(log, m)
    """  #948 (line in Coconut source)
    s, v = eigSH(trustSym(m)) if m == tr(m) else eig(m)  #949 (line in Coconut source)
    if rank(v) == rows(m):  #952 (line in Coconut source)
        return _coconut_tail_call_of(mXm)(mXm(v, diag(Vector((complex(func(complex(x))) for x in s)))), inv(v))  #951 (line in Coconut source)
    return _coconut_tail_call_of(error)("Sorry, matFunc requires a diagonalizable matrix")  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matFunc)  #943 (line in Coconut source)


__all__ = [  #957 (line in Coconut source)
    "asRowOf",  #958 (line in Coconut source)
    "chol",  #959 (line in Coconut source)
    "cholSolve",  #960 (line in Coconut source)
    "compactSVD",  #961 (line in Coconut source)
    "compactSVDTol",  #962 (line in Coconut source)
    "det",  #963 (line in Coconut source)
    "eig",  #964 (line in Coconut source)
    "eigenvalues",  #965 (line in Coconut source)
    "eigenvaluesSH",  #966 (line in Coconut source)
    "eigSH",  #967 (line in Coconut source)
    "eps",  #968 (line in Coconut source)
    "expm",  #969 (line in Coconut source)
    "gaussElim",  #970 (line in Coconut source)
    "geig",  #971 (line in Coconut source)
    "geigenvalues",  #972 (line in Coconut source)
    "geigSH",  #973 (line in Coconut source)
    "haussholder",  #974 (line in Coconut source)
    "Herm",  #975 (line in Coconut source)
    "hess",  #976 (line in Coconut source)
    "inv",  #977 (line in Coconut source)
    "invlndet",  #978 (line in Coconut source)
    "LDL",  #979 (line in Coconut source)
    "ldlPacked",  #980 (line in Coconut source)
    "ldlSolve",  #981 (line in Coconut source)
    "leftSV",  #982 (line in Coconut source)
    "linearSolve",  #983 (line in Coconut source)
    "linearSolveLS",  #984 (line in Coconut source)
    "linearSolveSVD",  #985 (line in Coconut source)
    "Lower",  #986 (line in Coconut source)
    "lSDiv",  #987 (line in Coconut source)
    "LU",  #988 (line in Coconut source)
    "lu",  #989 (line in Coconut source)
    "luFact",  #990 (line in Coconut source)
    "luPacked",  #991 (line in Coconut source)
    "luSolve",  #992 (line in Coconut source)
    "magnit",  #993 (line in Coconut source)
    "matFunc",  #994 (line in Coconut source)
    "mbChol",  #995 (line in Coconut source)
    "mTm",  #996 (line in Coconut source)
    "norm_0",  #997 (line in Coconut source)
    "norm_1",  #998 (line in Coconut source)
    "norm_2",  #999 (line in Coconut source)
    "norm_Frob",  #1000 (line in Coconut source)
    "norm_Inf",  #1001 (line in Coconut source)
    "norm_nuclear",  #1002 (line in Coconut source)
    "normalize",  #1003 (line in Coconut source)
    "null1",  #1004 (line in Coconut source)
    "null1sym",  #1005 (line in Coconut source)
    "nullspace",  #1006 (line in Coconut source)
    "nullspaceSVD",  #1007 (line in Coconut source)
    "orth",  #1008 (line in Coconut source)
    "orthSVD",  #1009 (line in Coconut source)
    "peps",  #1010 (line in Coconut source)
    "pinv",  #1011 (line in Coconut source)
    "pinvTol",  #1012 (line in Coconut source)
    "QR",  #1013 (line in Coconut source)
    "qr",  #1014 (line in Coconut source)
    "qrgr",  #1015 (line in Coconut source)
    "qrRaw",  #1016 (line in Coconut source)
    "rank",  #1017 (line in Coconut source)
    "ranksv",  #1018 (line in Coconut source)
    "rankSVD",  #1019 (line in Coconut source)
    "rcond",  #1020 (line in Coconut source)
    "relativeError",  #1021 (line in Coconut source)
    "rightSV",  #1022 (line in Coconut source)
    "rq",  #1023 (line in Coconut source)
    "schur",  #1024 (line in Coconut source)
    "singularValues",  #1025 (line in Coconut source)
    "sqrtm",  #1026 (line in Coconut source)
    "svd",  #1027 (line in Coconut source)
    "sym",  #1028 (line in Coconut source)
    "thinQR",  #1029 (line in Coconut source)
    "thinRQ",  #1030 (line in Coconut source)
    "thinSVD",  #1031 (line in Coconut source)
    "triDiagSolve",  #1032 (line in Coconut source)
    "triSolve",  #1033 (line in Coconut source)
    "trustSym",  #1034 (line in Coconut source)
    "unSym",  #1035 (line in Coconut source)
    "UpLo",  #1036 (line in Coconut source)
    "Upper", "_coconut_op_U3c_U5c_U3e"]  #1037 (line in Coconut source)
