#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb926669

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/tests/test_small_packages.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.StateVar, Data.Fix, and Math.NumberTheory.Logarithms.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import toList  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #8 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #8 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #8 (line in Coconut source)
from prelude.Data.Fix import Fix  #9 (line in Coconut source)
from prelude.Data.Fix import Mu  #9 (line in Coconut source)
from prelude.Data.Fix import Nu  #9 (line in Coconut source)
from prelude.Data.Fix import foldFix  #9 (line in Coconut source)
from prelude.Data.Fix import foldFixM  #9 (line in Coconut source)
from prelude.Data.Fix import foldMu  #9 (line in Coconut source)
from prelude.Data.Fix import foldNu  #9 (line in Coconut source)
from prelude.Data.Fix import hoistFix  #9 (line in Coconut source)
from prelude.Data.Fix import hoistFix_  #9 (line in Coconut source)
from prelude.Data.Fix import hoistMu  #9 (line in Coconut source)
from prelude.Data.Fix import hoistNu  #9 (line in Coconut source)
from prelude.Data.Fix import refoldM  #9 (line in Coconut source)
from prelude.Data.Fix import unFix  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldFix  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldFixM  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldMu  #9 (line in Coconut source)
from prelude.Data.Fix import unfoldNu  #9 (line in Coconut source)
from prelude.Data.Fix import unwrapFix  #9 (line in Coconut source)
from prelude.Data.Fix import unwrapMu  #9 (line in Coconut source)
from prelude.Data.Fix import unwrapNu  #9 (line in Coconut source)
from prelude.Data.Fix import wrapFix  #9 (line in Coconut source)
from prelude.Data.Fix import wrapMu  #9 (line in Coconut source)
from prelude.Data.Fix import wrapNu  #9 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #34 (line in Coconut source)
from prelude.Data.IORef import newIORef  #35 (line in Coconut source)
from prelude.Data.IORef import readIORef  #35 (line in Coconut source)
from prelude.Data.StateVar import StateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import get  #36 (line in Coconut source)
from prelude.Data.StateVar import makeGettableStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import makeSettableStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import makeStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import mapStateVar  #36 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U3d  #44 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U3d_U21  #44 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U7e  #44 (line in Coconut source)
from prelude.Data.StateVar import _coconut_op_U24_U7e_U21  #44 (line in Coconut source)
from prelude.Math.NumberTheory.Logarithms import integerLog10  #45 (line in Coconut source)
from prelude.Math.NumberTheory.Logarithms import integerLog2  #45 (line in Coconut source)
from prelude.Math.NumberTheory.Logarithms import integerLogBase  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)
from prelude.util import deriving  #47 (line in Coconut source)


def test_variables() -> None:  #50 (line in Coconut source)
    ref = unIO(newIORef(1))  #51 (line in Coconut source)
    var = unIO(atomically(newTVar(1)))  #52 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(ref, 5))  #53 (line in Coconut source)
    unIO((_coconut_op_U24_U7e)(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #54 (line in Coconut source)
    unIO((_coconut_op_U24_U3d_U21)(var, 10))  #55 (line in Coconut source)
    unIO((_coconut_op_U24_U7e_U21)(var, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))  #56 (line in Coconut source)
    assert (unIO(get(ref)), unIO(get(var)), unIO(get(readIORef(ref))), unIO(get(readTVar(var)))) == (6, 20, 6, 20)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_variables)  #50 (line in Coconut source)


def test_variables_of_your_own() -> None:  #60 (line in Coconut source)
    ref = unIO(newIORef(3))  #61 (line in Coconut source)
    double: StateVar[int] = makeStateVar(readIORef(ref).__fmap__(_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), lambda x: (_coconut_op_U24_U3d)(ref, x // 2))  #62 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(double, 10))  #63 (line in Coconut source)
    assert (unIO(get(ref)), unIO(get(double))) == (5, 10)  #64 (line in Coconut source)
    unIO((_coconut_op_U24_U7e)(double, (_coconut_complex_partial(_coconut.operator.add, {1: 2}, 2, ()))))  #65 (line in Coconut source)
    assert unIO(get(ref)) == 6  #66 (line in Coconut source)
    text = mapStateVar(int, str, double)  #67 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(text, "20"))  #68 (line in Coconut source)
    assert (unIO(get(text)), unIO(get(ref))) == ("20", 10)  #69 (line in Coconut source)
    unIO((_coconut_op_U24_U3d)(contramap(len, makeSettableStateVar(lambda n: (_coconut_op_U24_U3d)(ref, n))), "four"))  #70 (line in Coconut source)
    assert unIO(get(makeGettableStateVar(readIORef(ref)))) == 4  #71 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: get(T.cast(T.Any, 3)))), TypeError) and (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: (_coconut_op_U24_U3d)(3, 4))), TypeError)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_variables_of_your_own)  #60 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #75 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields_Lit(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #75 (line in Coconut source)
        __match_args__ = ('n',)  #75 (line in Coconut source)
        def __new__(cls, n: 'int') -> 'Lit[_coconut.typing.Any]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def n(self) -> 'int':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields_Lit(_coconut.typing.NamedTuple("Lit", [("n", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class Lit(_coconut_data_fields_Lit[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('n',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        n: int  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #75 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __match_args__ = ('x', 'y')  #78 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_1', y: '_coconut_typevar_A_1'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_1':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_1':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Add(_coconut.typing.NamedTuple("Add", [("x", '_coconut_typevar_A_1'), ("y", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Add(_coconut_data_fields_Add[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('x', 'y')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        x: _coconut_typevar_A_1  #78 (line in Coconut source)
        y: _coconut_typevar_A_1  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #78 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.Tuple['_coconut_typevar_A_2', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #81 (line in Coconut source)
        __match_args__ = ('x', 'y')  #81 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_2', y: '_coconut_typevar_A_2'):  #81 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_2':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_2':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_Mul(_coconut.typing.NamedTuple("Mul", [("x", '_coconut_typevar_A_2'), ("y", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class Mul(_coconut_data_fields_Mul[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('x', 'y')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        x: _coconut_typevar_A_2  #81 (line in Coconut source)
        y: _coconut_typevar_A_2  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #81 (line in Coconut source)


deriving("Functor", "Foldable", "Traversable")(Lit, Add, Mul)  #84 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    def value(layer: T.Any) -> int:  #87 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #87 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(layer: T.Any) -> None:  #87 (line in Coconut source)
        if _coconut.isinstance(layer, Lit) or _coconut.isinstance(layer, Add) or _coconut.isinstance(layer, Mul):  #87 (line in Coconut source)
            pass  #87 (line in Coconut source)
        else:  #87 (line in Coconut source)
            _coconut.match_must_be_total(layer)  #87 (line in Coconut source)

else:  #87 (line in Coconut source)
    @_coconut_match_params('1 layer', {"layer": 'T.Any', "return": 'int'})  #87 (line in Coconut source)
    def value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #87 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #89 (line in Coconut source)
                n = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Lit):  #89 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Lit and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Lit, 'Lit', 1)  #89 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                n = _coconut_match_set_name_n  #89 (line in Coconut source)

                return n  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #90 (line in Coconut source)
                x = _coconut_sentinel  #90 (line in Coconut source)
                y = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Add):  #90 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Add and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Add, 'Add', 2)  #90 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                y = _coconut_match_set_name_y  #90 (line in Coconut source)

                return x + y  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #91 (line in Coconut source)
                x = _coconut_sentinel  #91 (line in Coconut source)
                y = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Mul):  #91 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Mul and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Mul, 'Mul', 2)  #91 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #91 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5[1]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                y = _coconut_match_set_name_y  #91 (line in Coconut source)

                return x * y  #91 (line in Coconut source)



        if _coconut_match_check_0 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def value:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    def multiplying(layer: T.Any) -> T.Any:  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_match_params('0 layer', {"layer": 'T.Any', "return": 'T.Any'})  #94 (line in Coconut source)
    def multiplying(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #94 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_1:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #96 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #96 (line in Coconut source)
                x = _coconut_sentinel  #96 (line in Coconut source)
                y = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Add):  #96 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Add and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Add, 'Add', 2)  #96 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_7[1]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
                y = _coconut_match_set_name_y  #96 (line in Coconut source)

                return Mul(x, y)  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #97 (line in Coconut source)
                layer = _coconut_sentinel  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("layer" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("layer")  #97 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_8  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #97 (line in Coconut source)

                return layer  #97 (line in Coconut source)



        if _coconut_match_check_1 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def multiplying:', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




def halves(n: int) -> T.Any:  #100 (line in Coconut source)
    return Lit(n) if n < 2 else Add(n // 2, n - n // 2)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(halves)  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def three() -> Fix:  #103 (line in Coconut source)
    return _coconut_tail_call_of(Fix)(Add(Fix(Lit(1)), Fix(Lit(2))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(three)  #103 (line in Coconut source)


def test_fix() -> None:  #106 (line in Coconut source)
    assert foldFix(value, three()) == 3 and unwrapFix(three()) == unFix(three()) and wrapFix(Lit(1)) == Fix(Lit(1))  #107 (line in Coconut source)
    assert foldFix(value, unfoldFix(halves, 1000)) == 1000  #108 (line in Coconut source)
    assert foldFix(value, hoistFix(multiplying, three())) == 2 == foldFix(value, hoistFix_(multiplying, three()))  #109 (line in Coconut source)
    deep = unfoldFix(lambda n: Lit(0) if n == 0 else Add(n - 1, n - 1) if n < 3 else Mul(n - 1, 1), 5000)  #110 (line in Coconut source)
    assert foldFix(lambda layer: 1 + max([0, *toList(layer)]), deep) == 5001  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fix)  #106 (line in Coconut source)


def test_fix_with_effects() -> None:  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def positive(layer: T.Any) -> Maybe[int]:  #115 (line in Coconut source)
        if value(layer) > 0:  #115 (line in Coconut source)
            return _coconut_tail_call_of(Just)(value(layer))  #115 (line in Coconut source)
        return nothing  #115 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(positive, None, lambda: {"T": lambda: T, "Maybe": lambda: Maybe, "int": lambda: int})  #115 (line in Coconut source)


    assert foldFixM(positive, three()) == Just(3) and foldFixM(positive, Fix(Add(Fix(Lit(0)), Fix(Lit(2))))) == nothing  #116 (line in Coconut source)
    assert (  #117 (line in Coconut source)
        unfoldFixM(lambda n: Just(halves(n)), 3) == Just(unfoldFix(halves, 3))  #118 (line in Coconut source)
        and refoldM(positive, lambda n: Just(halves(n)), 7) == Just(7))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fix_with_effects)  #114 (line in Coconut source)


def test_mu_and_nu() -> None:  #123 (line in Coconut source)
    mu, nu = unfoldMu(halves, 5), unfoldNu(halves, 5)  #124 (line in Coconut source)
    assert foldMu(value, mu) == 5 == foldNu(value, nu)  #125 (line in Coconut source)
    assert foldMu(value, hoistMu(multiplying, mu)) == 1 == foldNu(value, hoistNu(multiplying, nu))  #126 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        wrapMu(unwrapMu(mu)) == mu  #128 (line in Coconut source)
        and wrapNu(unwrapNu(nu)) == nu  #129 (line in Coconut source)
        and mu != unfoldMu(halves, 6)  #130 (line in Coconut source)
        and hash(mu) == hash(unfoldMu(halves, 5)))  #131 (line in Coconut source)
    assert foldMu(value, wrapMu(Add(mu, mu))) == 10 == foldNu(value, wrapNu(Add(nu, nu)))  #133 (line in Coconut source)
    assert (  #134 (line in Coconut source)
        repr(unfoldMu(halves, 1)) == f"unfoldMu(unFix, {Fix(Lit(1))!r})" and (isinstance)(mu, Mu) and (isinstance)(nu, Nu))  #135 (line in Coconut source)
# a Nu can go on forever:
    forever = unfoldNu(lambda n: Add(n + 1, n), 0)  #138 (line in Coconut source)
    assert unwrapNu(unwrapNu(forever).x).x.seed == 2  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mu_and_nu)  #123 (line in Coconut source)


def test_logarithms() -> None:  #142 (line in Coconut source)
    bases = [2, 3, 7, 10, 1000]  #143 (line in Coconut source)
    assert all(  #144 (line in Coconut source)
        (integerLogBase(b, b**k + d) == (k - 1 if d < 0 else k)  #145 (line in Coconut source)
        for b in bases for k in (1, 2, 5, 64, 301) for d in (-1, 0, 1)))  #146 (line in Coconut source)
    assert [integerLog2(n) for n in (1, 2, 1023, 1024)] == [0, 1, 9, 10] and integerLog10(10**5000) == 5000  #148 (line in Coconut source)
    assert None not in [raised(_coconut_implicit_lambda(lambda _=None: integerLogBase(2, 0))), raised(_coconut_implicit_lambda(lambda _=None: integerLogBase(1, 5))), raised(_coconut_implicit_lambda(lambda _=None: integerLog2(0)))]  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logarithms)  #142 (line in Coconut source)
